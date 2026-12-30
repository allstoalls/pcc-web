# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647(state, local_t2p_l7826_5c4f7dfb09_0, local_t2p_l7827_816d2a8257_1, local_t2p_l7828_c7ca7c0d28_2, local_t2p_l7829_525be58a2b_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647, unit_557cc4ea44b0, unit_c5fed1039dd5, unit_ddc2b1196e06, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff93597647 = True
    with state._heap.frame(state, (local_t2p_l7826_5c4f7dfb09_0, local_t2p_l7827_816d2a8257_1, local_t2p_l7828_c7ca7c0d28_2, local_t2p_l7829_525be58a2b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7826_5c4f7dfb09_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7828_c7ca7c0d28_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l7830_08691f4281_10 = value_10
                _roots.scopes[-1].append(local_t2p_l7830_08691f4281_10)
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
                value_12 = local_t2p_l7830_08691f4281_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7828_c7ca7c0d28_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("Node")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_13, value_16, value_17)
                local_t2p_l7831_d7450b21ef_18 = value_18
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
                value_20 = local_t2p_l7828_c7ca7c0d28_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                value_22 = value_21 != 7
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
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
                value_25 = local_t2p_l7827_816d2a8257_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7828_c7ca7c0d28_2.get()
                _stmt_stack[-1].append(value_26)
                if value_26.tag != 7:
                    raise PortableFault(1, None)
                value_27 = value_26._read(0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_28)
                if not isinstance(value_25, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_25.check(state._heap, value_27, 1, "t2p: invalid weak-table handle")
                value_29 = _roots.keep(value_25.entries.get(id(value_27)))
                if value_29 is None:
                    value_30 = value_28
                else:
                    value_31 = _storage._copy_722c8d56560652(value_29[1], False)
                    _stmt_stack[-1].append(value_31)
                    value_30 = value_31
                value_32 = _roots.keep(value_30)
                local_t2p_l7832_2a4f7c3186_32 = value_32
                _roots.scopes[-1].append(local_t2p_l7832_2a4f7c3186_32)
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
                value_34 = local_t2p_l7832_2a4f7c3186_32
                value_35 = _storage._read_tag_722c8d56560652(value_34, _roots.operands[-1])
                value_36 = value_35 != 0
                if value_36:
                    try:
                        value_37 = local_t2p_l7832_2a4f7c3186_32
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _roots.operands[0].append(value_38)
                        return value_38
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
                value_39 = local_t2p_l7830_08691f4281_10
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7831_d7450b21ef_18
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = _Vector([], 0)
                        local_t2p_l7833_984c29c5a7_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l7833_984c29c5a7_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_sequen_c9f062d718(state, value_40, value_42, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l7834_965b76ae31_48 = value_48
                _roots.scopes[-1].append(local_t2p_l7834_965b76ae31_48)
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
                value_50 = local_t2p_l7827_816d2a8257_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7828_c7ca7c0d28_2.get()
                _stmt_stack[-1].append(value_51)
                if value_51.tag != 7:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7834_965b76ae31_48
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                if not isinstance(value_50, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_50.check(state._heap, value_52, 1, "t2p: invalid weak-table handle")
                value_50.set_entry(value_52, value_54)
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
                value_55 = local_t2p_l7834_965b76ae31_48
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _roots.operands[0].append(value_56)
                return value_56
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5(state, local_t2p_l7862_72bc52c019_0, local_t2p_l7863_45f34bfa04_1, local_t2p_l7864_fb6ebf8664_2, local_t2p_l7865_80d40ba200_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_c6954235e807, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7415a46dd5 = True
    with state._heap.frame(state, (local_t2p_l7862_72bc52c019_0, local_t2p_l7863_45f34bfa04_1, local_t2p_l7864_fb6ebf8664_2, local_t2p_l7865_80d40ba200_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7862_72bc52c019_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7862_72bc52c019_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7864_fb6ebf8664_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_10, value_13)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7863_45f34bfa04_1.get()
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_8, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l7866_9299fa1265_18 = value_18
                _roots.scopes[-1].append(local_t2p_l7866_9299fa1265_18)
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
                value_20 = local_t2p_l7866_9299fa1265_18
                value_21 = _storage._read_tag_722c8d56560652(value_20, _roots.operands[-1])
                value_22 = value_21 == 4
                if value_22:
                    value_24 = local_t2p_l7866_9299fa1265_18
                    if value_24.tag != 4:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    value_23 = value_25
                else:
                    value_23 = ""
                local_t2p_l7867_d462d1c092_25 = value_23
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
                value_27 = local_t2p_l7863_45f34bfa04_1.get()
                value_28 = value_27 == "dir"
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l7867_d462d1c092_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_30)
                        local_t2p_l7868_e9d014b622_31 = value_31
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
                        value_33 = local_t2p_l7868_e9d014b622_31
                        value_34 = value_33 == "ltr"
                        value_35 = value_34
                        if not value_34:
                            value_36 = local_t2p_l7868_e9d014b622_31
                            value_37 = value_36 == "rtl"
                            value_35 = value_37
                        value_38 = value_35
                        if not value_35:
                            value_39 = local_t2p_l7868_e9d014b622_31
                            value_40 = value_39 == "auto"
                            value_38 = value_40
                        if value_38:
                            value_42 = local_t2p_l7868_e9d014b622_31
                            value_41 = value_42
                        else:
                            value_41 = ""
                        value_43 = _Cell(value_41)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_43)
                        _stmt_stack[-1].append(value_44)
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
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l7867_d462d1c092_25
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_46)
                _stmt_stack[-1].append(value_47)
                _roots.operands[0].append(value_47)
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

def fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053(state, local_t2p_l7917_cee87fd5d2_0) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = False
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7917_cee87fd5d2_0, _leaf_result))

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932(state, local_t2p_l7979_db1af7797d_0, local_t2p_l7980_da38b598f4_1, local_t2p_l7981_13b5af3ec5_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932 = True
    with state._heap.frame(state, (local_t2p_l7979_db1af7797d_0, local_t2p_l7980_da38b598f4_1, local_t2p_l7981_13b5af3ec5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7979_db1af7797d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7980_da38b598f4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b(state, local_t2p_l8054_9a0c3feb05_0, local_t2p_l8055_b323ae9f46_1, local_t2p_l8056_69d0a8fc93_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b, unit_7dbcdaa0f0fa, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b = True
    with state._heap.frame(state, (local_t2p_l8054_9a0c3feb05_0, local_t2p_l8055_b323ae9f46_1, local_t2p_l8056_69d0a8fc93_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l8054_9a0c3feb05_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l8055_b323ae9f46_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_8)
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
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
