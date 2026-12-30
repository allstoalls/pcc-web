# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3(state, local_t2p_l7780_ea4d00b953_0, local_t2p_l7781_07c489332a_1, local_t2p_l7782_e62430c08d_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3, unit_ada849b1a10f, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_8 as unit_ada849b1a10f
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4b755921b3 = True
    with state._heap.frame(state, (local_t2p_l7780_ea4d00b953_0, local_t2p_l7781_07c489332a_1, local_t2p_l7782_e62430c08d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7780_ea4d00b953_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7781_07c489332a_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ada849b1a10f.fn_t2p_rt_browser_html_attributes_ts_script_c7b219cbfc(state, value_5, value_8)
                local_t2p_l7783_4fdcbf1310_9 = value_9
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
                value_11 = local_t2p_l7782_e62430c08d_2.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = len(value_12.cells)
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 == 0.0
                if value_16:
                    _stmt_stack.append([])
                    try:
                        value_17 = _Cell("Missing script source")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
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
                value_19 = local_t2p_l7780_ea4d00b953_0.get()
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7783_4fdcbf1310_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("src")
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7782_e62430c08d_2.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = 0.0
                if math.isnan(value_28):
                    value_28 = 0
                elif math.isinf(value_28):
                    value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                else:
                    value_28 = int(value_28)
                value_29 = int(value_28) & ((1 << 64) - 1)
                if value_29 < 0 or value_29 >= len(value_27.cells):
                    raise PortableFault(1, None)
                value_30 = value_27.cells[value_29].get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("Failed to set the 'src' property on 'HTMLScriptElement': ")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_32, value_33)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_22, value_24, value_25, value_35)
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
                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa(state, local_t2p_l7904_fd7ddf5c31_0, local_t2p_l7905_9136c67718_1, local_t2p_l7906_1f178b5a00_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa, unit_b242767a311b, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_5 as unit_b242767a311b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_6f3f1ff2fa = True
    with state._heap.frame(state, (local_t2p_l7904_fd7ddf5c31_0, local_t2p_l7905_9136c67718_1, local_t2p_l7906_1f178b5a00_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l7905_9136c67718_1.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[8].get() if value_7._addressed & (1 << 8) else value_7._fields[8])
                local_t2p_l7907_1ab6e3e26b_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7907_1ab6e3e26b_8)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7908_0821b12feb_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l7908_0821b12feb_9
                            value_12 = local_t2p_l7907_1ab6e3e26b_8
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l7907_1ab6e3e26b_8
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l7908_0821b12feb_9
                                value_22 = value_21
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, value_25)
                                value_27 = local_t2p_l7906_1f178b5a00_2.get()
                                value_28 = value_26 == value_27
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_29 = local_t2p_l7904_fd7ddf5c31_0.get()
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = local_t2p_l7905_9136c67718_1.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = local_t2p_l7908_0821b12feb_9
                                        if value_29 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_29.invoke(value_30, value_31)
                                        _stmt_stack[-1].append(value_32)
                                        _roots.operands[0].append(value_32)
                                        return value_32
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
                                value_33 = local_t2p_l7908_0821b12feb_9
                                value_34 = value_33 + 1.0
                                local_t2p_l7908_0821b12feb_9 = value_34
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
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907(state, local_t2p_l7929_359696d6cb_0, local_t2p_l7930_ab8a9dd858_1, local_t2p_l7931_773f5dd822_2, local_t2p_l7932_c364756c91_3, local_t2p_l7933_65564fed4f_4, local_t2p_l7934_4c47999a01_5, local_t2p_l7935_56050ee2b4_6, local_t2p_l7936_682b4903c5_7):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907, unit_0aef2788fb05, unit_3fe2d36104ed, unit_557cc4ea44b0, unit_59335cdda90e, unit_63336971e538, unit_a3d24487e414, unit_ac2a4879f67a, unit_b242767a311b, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_5 as unit_b242767a311b
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_74a4bf6907 = True
    with state._heap.frame(state, (local_t2p_l7929_359696d6cb_0, local_t2p_l7930_ab8a9dd858_1, local_t2p_l7931_773f5dd822_2, local_t2p_l7932_c364756c91_3, local_t2p_l7933_65564fed4f_4, local_t2p_l7934_4c47999a01_5, local_t2p_l7935_56050ee2b4_6, local_t2p_l7936_682b4903c5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l7929_359696d6cb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7935_56050ee2b4_6.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l7937_b121eb27a6_14 = value_14
                _roots.scopes[-1].append(local_t2p_l7937_b121eb27a6_14)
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
                value_16 = local_t2p_l7937_b121eb27a6_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7935_56050ee2b4_6.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("Element")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_17, value_20, value_21)
                local_t2p_l7938_870d46c4f5_22 = value_22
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
                value_24 = local_t2p_l7935_56050ee2b4_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._read_tag_722c8d56560652(value_24, _roots.operands[-1])
                value_26 = value_25 != 7
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        _roots.operands[0].append(value_28)
                        return value_28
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
                value_29 = local_t2p_l7931_773f5dd822_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l7935_56050ee2b4_6.get()
                _stmt_stack[-1].append(value_30)
                if value_30.tag != 7:
                    raise PortableFault(1, None)
                value_31 = value_30._read(0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_32)
                if not isinstance(value_29, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_29.check(state._heap, value_31, 1, "t2p: invalid weak-table handle")
                value_33 = _roots.keep(value_29.entries.get(id(value_31)))
                if value_33 is None:
                    value_34 = value_32
                else:
                    value_35 = _storage._copy_722c8d56560652(value_33[1], False)
                    _stmt_stack[-1].append(value_35)
                    value_34 = value_35
                value_36 = _roots.keep(value_34)
                local_t2p_l7939_92ce8b3f10_36 = value_36
                _roots.scopes[-1].append(local_t2p_l7939_92ce8b3f10_36)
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
                value_38 = local_t2p_l7939_92ce8b3f10_36
                value_39 = _storage._read_tag_722c8d56560652(value_38, _roots.operands[-1])
                value_40 = value_39 != 0
                if value_40:
                    try:
                        value_41 = local_t2p_l7939_92ce8b3f10_36
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _roots.operands[0].append(value_42)
                        return value_42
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l7937_b121eb27a6_14
                        if value_43 is None:
                            raise PortableFault(1, None)
                        value_44 = value_43.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l7938_870d46c4f5_22
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l7935_56050ee2b4_6.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _roots.keep(unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_Attrib_2cb22ae501(value_49, value_51))
                        local_t2p_l7940_6e99d247a6_52 = _roots.bind(_Cell(value_52))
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
                    value_54 = _roots.keep(local_t2p_l7940_6e99d247a6_52)
                    value_55 = value_54
                local_t2p_l7941_ba21f5dc26_55 = value_55
                _roots.scopes[-1].append(local_t2p_l7941_ba21f5dc26_55)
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
                value_57 = local_t2p_l7930_ab8a9dd858_1.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _storage._copy_722c8d56560652(value_57, False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l7933_65564fed4f_4.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l7934_4c47999a01_5.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l7941_ba21f5dc26_55
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = value_67.clone() if value_67 is not None else None
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = value_70.clone() if value_70 is not None else None
                        value_72 = _Cell(value_71)
                        value_73 = capture2.get()
                        value_74 = _Cell(value_73)
                        return value_66(value_69, value_72, value_74)
                    return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15), (state, capture0, capture1, capture2,))
                value_75 = _roots.keep(value_66(value_61, value_63, value_65))
                value_76 = value_75
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke(argument0, argument1):
                        return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_77()
                    return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_07aec44da2), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = value_78
                _stmt_stack[-1].append(value_79)
                def value_80():
                    def invoke(argument0):
                        return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053(state, _Cell(argument0))
                    def clone():
                        return value_80()
                    return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_6b82e2c053), (state, ))
                value_81 = _roots.keep(value_80())
                value_82 = value_81
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l7941_ba21f5dc26_55
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                def value_85(capture0):
                    def invoke(argument1):
                        return unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa(state, capture0, _Cell(argument1))
                    def clone():
                        value_86 = capture0.get()
                        value_87 = _Cell(value_86)
                        return value_85(value_87)
                    return _Function(unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa, invoke, clone, state._function_code(unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_t2p_st_b86a2554fa), (state, capture0,))
                value_88 = _roots.keep(value_85(value_84))
                value_89 = value_88
                _stmt_stack[-1].append(value_89)
                def value_90():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_90()
                    return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a), (state, ))
                value_91 = _roots.keep(value_90())
                value_92 = value_91
                _stmt_stack[-1].append(value_92)
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_76, value_79, value_82, value_89, value_92,))
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_59, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_96)
                _stmt_stack[-1].append(value_97)
                local_t2p_l7942_a983d3aace_97 = value_97
                _roots.scopes[-1].append(local_t2p_l7942_a983d3aace_97)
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
                value_99 = local_t2p_l7942_a983d3aace_97
                value_100 = _storage._read_tag_722c8d56560652(value_99, _roots.operands[-1])
                value_101 = value_100 == 7
                if value_101:
                    with _roots.heap.scope_context:
                        try:
                            value_102 = None
                            try:
                                value_104 = local_t2p_l7942_a983d3aace_97
                                if value_104.tag != 7:
                                    raise PortableFault(1, None)
                                value_105 = value_104._read(0)
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                value_103 = value_106
                            except PortableFault as value_107:
                                value_102 = value_107
                                value_103 = None
                            if value_102 is not None:
                                raise value_102
                            value_103._cell(10).value = True
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_108 = local_t2p_l7941_ba21f5dc26_55
                                    value_109 = _Cell(value_108)
                                    value_110 = _Vector([value_109], 1)
                                    local_t2p_l7943_6ebd6a024f_110 = _roots.bind(_Cell(value_110))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_112 = _roots.keep(local_t2p_l7943_6ebd6a024f_110)
                                value_113 = value_112
                            local_t2p_l7944_91564f73e1_113 = value_113
                            _roots.scopes[-1].append(local_t2p_l7944_91564f73e1_113)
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
                            value_115 = local_t2p_l7932_c364756c91_3.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l7942_a983d3aace_97
                            if value_116.tag != 7:
                                raise PortableFault(1, None)
                            value_117 = value_116._read(0)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l7944_91564f73e1_113
                            if not isinstance(value_115, _WeakMap):
                                raise PortableFault(1, "t2p: invalid weak-table handle")
                            value_115.check(state._heap, value_117, 1, "t2p: invalid weak-table handle")
                            value_115.set_entry(value_117, value_118)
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
                value_119 = local_t2p_l7931_773f5dd822_2.get()
                _stmt_stack[-1].append(value_119)
                value_120 = local_t2p_l7935_56050ee2b4_6.get()
                _stmt_stack[-1].append(value_120)
                if value_120.tag != 7:
                    raise PortableFault(1, None)
                value_121 = value_120._read(0)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l7942_a983d3aace_97
                value_123 = _storage._copy_722c8d56560652(value_122, False)
                _stmt_stack[-1].append(value_123)
                if not isinstance(value_119, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_119.check(state._heap, value_121, 1, "t2p: invalid weak-table handle")
                value_119.set_entry(value_121, value_123)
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
                value_124 = local_t2p_l7942_a983d3aace_97
                value_125 = _storage._copy_722c8d56560652(value_124, False)
                _roots.operands[0].append(value_125)
                return value_125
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6(state, local_t2p_l8009_ac581f82ad_0, local_t2p_l8010_f8ac981207_1) -> bool:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6, unit_7dbcdaa0f0fa, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6 = True
    with state._heap.frame(state, (local_t2p_l8009_ac581f82ad_0, local_t2p_l8010_f8ac981207_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l8010_f8ac981207_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 4
                if value_5:
                    value_7 = local_t2p_l8010_f8ac981207_1.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7.tag != 4:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_9)
                    value_6 = value_10
                else:
                    value_11 = -(1.0)
                    value_6 = value_11
                local_t2p_l8011_987af6a0f4_11 = value_6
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
                value_13 = local_t2p_l8011_987af6a0f4_11
                value_14 = value_13 < 0.0
                value_15 = value_14
                if not value_14:
                    value_16 = local_t2p_l8011_987af6a0f4_11
                    value_17 = local_t2p_l8009_ac581f82ad_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_18)
                    _stmt_stack[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _stmt_stack[-1].append(value_20)
                    value_21 = len(value_20.cells)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    value_23 = float(value_22)
                    value_24 = value_16 >= value_23
                    value_15 = value_24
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1(state, local_t2p_l8057_debb867ce3_0, local_t2p_l8058_a9ce544794_1, local_t2p_l8059_1af47646b7_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_7dbcdaa0f0fa, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1 = True
    with state._heap.frame(state, (local_t2p_l8057_debb867ce3_0, local_t2p_l8058_a9ce544794_1, local_t2p_l8059_1af47646b7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l8057_debb867ce3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l8058_a9ce544794_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l8060_7747c679ad_7 = value_7
                _roots.scopes[-1].append(local_t2p_l8060_7747c679ad_7)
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
                value_9 = local_t2p_l8059_1af47646b7_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Failed to execute 'item' on 'HTMLCollection': ")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_10, value_11, value_12)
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
                value_14 = local_t2p_l8059_1af47646b7_2.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = 0.0
                if math.isnan(value_16):
                    value_16 = 0
                elif math.isinf(value_16):
                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                else:
                    value_16 = int(value_16)
                value_17 = int(value_16) & ((1 << 64) - 1)
                if value_17 < 0 or value_17 >= len(value_15.cells):
                    raise PortableFault(1, None)
                value_18 = value_15.cells[value_17].get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_20)
                local_t2p_l8061_704f8762e1_21 = value_21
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
                value_23 = local_t2p_l8060_7747c679ad_7
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l8062_6831ee8103_25 = value_25
                _roots.scopes[-1].append(local_t2p_l8062_6831ee8103_25)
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
                value_27 = local_t2p_l8060_7747c679ad_7
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8061_704f8762e1_21
                value_32 = local_t2p_l8062_6831ee8103_25
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = len(value_33.cells)
                value_35 = int(value_34) & ((1 << 64) - 1)
                value_36 = float(value_35)
                value_37 = value_31 < value_36
                if value_37:
                    value_39 = local_t2p_l8062_6831ee8103_25
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l8061_704f8762e1_21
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
                    value_38 = value_44
                else:
                    value_45 = -(1.0)
                    value_38 = value_45
                value_46 = _Cell(value_38)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_8846c6624a(state, value_30, value_46)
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
