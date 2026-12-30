# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_html_attributes_ts_collap_d17b64a1be(state, local_t2p_l7_cf2c831fd4_0) -> str:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_collap_d17b64a1be"
    with state._heap.frame(state, (local_t2p_l7_cf2c831fd4_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l7_cf2c831fd4_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l8_73d7c64049_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l8_73d7c64049_5)
                    value_8 = value_7
                local_t2p_l9_48b1474cb7_8 = value_8
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_8)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l10_bfb1783f2d_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l10_bfb1783f2d_10)
                    value_13 = value_12
                local_t2p_l11_3de17e38ad_13 = value_13
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_13)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l12_ce5cecb714_14 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l13_7c5e0b83ce_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l13_7c5e0b83ce_15
                            value_18 = local_t2p_l9_48b1474cb7_8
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
                            try:
                                value_25 = local_t2p_l9_48b1474cb7_8
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l13_7c5e0b83ce_15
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
                                local_t2p_l14_1e0578a88a_30 = value_30
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l14_1e0578a88a_30
                                value_33 = value_32 == 9.0
                                value_34 = value_33
                                if not value_33:
                                    value_35 = local_t2p_l14_1e0578a88a_30
                                    value_36 = value_35 == 10.0
                                    value_34 = value_36
                                value_37 = value_34
                                if not value_34:
                                    value_38 = local_t2p_l14_1e0578a88a_30
                                    value_39 = value_38 == 12.0
                                    value_37 = value_39
                                value_40 = value_37
                                if not value_37:
                                    value_41 = local_t2p_l14_1e0578a88a_30
                                    value_42 = value_41 == 13.0
                                    value_40 = value_42
                                value_43 = value_40
                                if not value_40:
                                    value_44 = local_t2p_l14_1e0578a88a_30
                                    value_45 = value_44 == 32.0
                                    value_43 = value_45
                                if value_43:
                                    try:
                                        value_46 = local_t2p_l11_3de17e38ad_13
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_48 = len(value_47.cells)
                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                        value_50 = float(value_49)
                                        value_51 = value_50 != 0.0
                                        local_t2p_l12_ce5cecb714_14 = value_51
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_52 = local_t2p_l12_ce5cecb714_14
                                if value_52:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l11_3de17e38ad_13
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = value_54.capacity
                                        try:
                                            value_54.cells.append(_Cell(32.0))
                                            value_56 = len(value_54.cells)
                                            value_54.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                            if value_54.capacity != value_55:
                                                value_54.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                local_t2p_l12_ce5cecb714_14 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l11_3de17e38ad_13
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l14_1e0578a88a_30
                                value_60 = value_58.capacity
                                try:
                                    value_58.cells.append(_Cell(value_59))
                                    value_61 = len(value_58.cells)
                                    value_58.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                    if value_58.capacity != value_60:
                                        value_58.owner = object()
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
                            try:
                                value_62 = local_t2p_l13_7c5e0b83ce_15
                                value_63 = value_62 + 1.0
                                local_t2p_l13_7c5e0b83ce_15 = value_63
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
                value_64 = local_t2p_l11_3de17e38ad_13
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _stmt_stack[-1].append(value_65)
                value_66 = 0.0
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = local_t2p_l11_3de17e38ad_13
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _stmt_stack[-1].append(value_69)
                value_70 = len(value_69.cells)
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = value_72
                if math.isnan(value_73):
                    value_73 = 0
                elif math.isinf(value_73):
                    value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                else:
                    value_73 = int(value_73)
                value_74 = int(value_73) & ((1 << 64) - 1)
                if value_67 < 0 or value_74 < value_67 or value_74 > len(value_65.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_75 = _roots.keep(bytearray())
                for value_76 in range(value_67, value_74):
                    value_77 = _roots.keep(value_65.cells[value_76].get())
                    if not (0 <= value_77 <= 65535) or int(value_77) != value_77:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_78 = int(value_77)
                    value_75.append(value_78 & 255)
                    value_75.append(value_78 >> 8)
                try:
                    value_79 = value_75.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_79
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e, unit_557cc4ea44b0, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_c234f01b7e3f, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f5afdef74e = True
    with state._heap.frame(state, (local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l167_539316a31d_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 4
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("t2p: DOMStringMap symbol assignment needs expando storage")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_8)
                        _stmt_stack[-1].append(value_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        raise _Return(None)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l168_b0cb593167_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Failed to set a named property on 'DOMStringMap': ")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_11, value_12)
                local_t2p_l169_cfb1510321_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l167_539316a31d_2.get()
                _stmt_stack[-1].append(value_15)
                if value_15.tag != 4:
                    raise PortableFault(1, None)
                value_16 = value_15._read(0)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, value_17)
                local_t2p_l170_ee05324780_18 = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l170_ee05324780_18
                value_21 = value_20 == ""
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l165_e9f40e69ab_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("SyntaxError")
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l167_539316a31d_2.get()
                        _stmt_stack[-1].append(value_25)
                        if value_25.tag != 4:
                            raise PortableFault(1, None)
                        value_26 = value_25._read(0)
                        value_27 = "Failed to set a named property '" + value_26
                        value_28 = value_27 + "' on 'DOMStringMap': '"
                        value_29 = local_t2p_l167_539316a31d_2.get()
                        _stmt_stack[-1].append(value_29)
                        if value_29.tag != 4:
                            raise PortableFault(1, None)
                        value_30 = value_29._read(0)
                        value_31 = value_28 + value_30
                        value_32 = value_31 + "' is not a valid property name."
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_23, value_24, value_33)
                        _stmt_stack[-1].append(value_34)
                        raise _Thrown("_exception_e18b50ad06c684", value_34, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l170_ee05324780_18
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb(state, value_36)
                value_38 = not (value_37)
                if value_38:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l165_e9f40e69ab_0.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("InvalidCharacterError")
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l170_ee05324780_18
                        value_43 = "Invalid data attribute name: " + value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_1ed7532854(state, value_40, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        raise _Thrown("_exception_e18b50ad06c684", value_45, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_46 = local_t2p_l165_e9f40e69ab_0.get()
                _stmt_stack[-1].append(value_46)
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                _stmt_stack[-1].append(value_47)
                value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l166_17780fbaaa_1.get()
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l170_ee05324780_18
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l169_cfb1510321_13
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_49, value_51, value_53, value_55)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3, local_t2p_l219_02df5149c4_4, local_t2p_l220_e44eb8cb0e_5):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af, unit_232313f05355, unit_978244ecfe9e, unit_bc6bfd611a40, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_e4c95176af = True
    with state._heap.frame(state, (local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3, local_t2p_l219_02df5149c4_4, local_t2p_l220_e44eb8cb0e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l216_8c17a7d239_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l219_02df5149c4_4.get()
                _stmt_stack[-1].append(value_8)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_9 = value_7.invoke(value_8)
                local_t2p_l221_d6c300ab65_9 = value_9
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l220_e44eb8cb0e_5.get()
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
                        value_17 = local_t2p_l217_b4ca42f6f8_2.get()
                        value_18 = "Failed to set the '" + value_17
                        value_19 = value_18 + "' property on 'HTMLMetaElement': 1 argument required, but only 0 present."
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        _roots.operands[0].append(value_21)
                        return value_21
                    except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l215_d22d0faa12_0.get()
                _stmt_stack[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l221_d6c300ab65_9
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l218_d0778f7314_3.get()
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l220_e44eb8cb0e_5.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = 0.0
                if math.isnan(value_32):
                    value_32 = 0
                elif math.isinf(value_32):
                    value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                else:
                    value_32 = int(value_32)
                value_33 = int(value_32) & ((1 << 64) - 1)
                if value_33 < 0 or value_33 >= len(value_31.cells):
                    raise PortableFault(1, None)
                value_34 = value_31.cells[value_33].get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l217_b4ca42f6f8_2.get()
                value_37 = "Failed to set the '" + value_36
                value_38 = value_37 + "' property on 'HTMLMetaElement': "
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_35, value_39)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_25, value_27, value_29, value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0(state, local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_f1b9a8b4c0 = True
    with state._heap.frame(state, (local_t2p_l244_a1c0e986e2_0, local_t2p_l245_2dbae27358_1, local_t2p_l246_0cb76d6b74_2, local_t2p_l247_8ba40fafca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: defining properties on a NodeList requires WebIDL expando storage")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_5)
                _stmt_stack[-1].append(value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853(state, local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853, unit_557cc4ea44b0, unit_7dbcdaa0f0fa, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853 = True
    with state._heap.frame(state, (local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l425_ecf64a3b95_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = value_4.tag
                value_6 = value_5 != 4
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                    except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l425_ecf64a3b95_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 4:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_10)
                local_t2p_l426_7af04a8f4d_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l424_7b20a309d4_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l427_7597dba74e_15 = value_15
                _roots.scopes[-1].append(local_t2p_l427_7597dba74e_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l426_7af04a8f4d_11
                value_18 = value_17 >= 0.0
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l426_7af04a8f4d_11
                        value_20 = local_t2p_l427_7597dba74e_15
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = len(value_21.cells)
                        value_23 = int(value_22) & ((1 << 64) - 1)
                        value_24 = float(value_23)
                        value_25 = value_19 < value_24
                        if value_25:
                            value_27 = local_t2p_l423_fc274b76e1_0.get()
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l427_7597dba74e_15
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l426_7af04a8f4d_11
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
                            value_36 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_28, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_26 = value_36
                        else:
                            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_37)
                            value_26 = value_37
                        _roots.operands[0].append(value_26)
                        return value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l425_ecf64a3b95_2.get()
                _stmt_stack[-1].append(value_38)
                if value_38.tag != 4:
                    raise PortableFault(1, None)
                value_39 = value_38._read(0)
                value_40 = value_39 == "item"
                value_41 = value_40
                if not value_40:
                    value_42 = local_t2p_l425_ecf64a3b95_2.get()
                    _stmt_stack[-1].append(value_42)
                    if value_42.tag != 4:
                        raise PortableFault(1, None)
                    value_43 = value_42._read(0)
                    value_44 = value_43 == "length"
                    value_41 = value_44
                value_45 = value_41
                if not value_41:
                    value_46 = local_t2p_l425_ecf64a3b95_2.get()
                    _stmt_stack[-1].append(value_46)
                    if value_46.tag != 4:
                        raise PortableFault(1, None)
                    value_47 = value_46._read(0)
                    value_48 = value_47 == "namedItem"
                    value_45 = value_48
                value_49 = value_45
                if not value_45:
                    value_50 = local_t2p_l425_ecf64a3b95_2.get()
                    _stmt_stack[-1].append(value_50)
                    if value_50.tag != 4:
                        raise PortableFault(1, None)
                    value_51 = value_50._read(0)
                    value_52 = value_51 == "constructor"
                    value_49 = value_52
                if value_49:
                    _stmt_stack.append([])
                    try:
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_53)
                        _roots.operands[0].append(value_53)
                        return value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l424_7b20a309d4_1.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l425_ecf64a3b95_2.get()
                _stmt_stack[-1].append(value_56)
                if value_56.tag != 4:
                    raise PortableFault(1, None)
                value_57 = value_56._read(0)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58(state, value_55, value_58)
                local_t2p_l428_bb839307d8_59 = value_59
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l428_bb839307d8_59
                value_62 = value_61 < 0.0
                if value_62:
                    value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_64)
                    value_63 = value_64
                else:
                    value_65 = local_t2p_l423_fc274b76e1_0.get()
                    _stmt_stack[-1].append(value_65)
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l428_bb839307d8_59
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_66, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_63 = value_69
                _roots.operands[0].append(value_63)
                return value_63
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e(state, local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3, local_t2p_l471_c83676c4ec_4, local_t2p_l472_0e053d156a_5):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_7dbcdaa0f0fa
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_7 as unit_7dbcdaa0f0fa
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e = True
    with state._heap.frame(state, (local_t2p_l467_77efe3b9a4_0, local_t2p_l468_2160f67ed6_1, local_t2p_l469_aa49a37ac2_2, local_t2p_l470_0dc2b312c2_3, local_t2p_l471_c83676c4ec_4, local_t2p_l472_0e053d156a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l468_2160f67ed6_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l471_c83676c4ec_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l469_aa49a37ac2_2.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_10 = value_7.invoke(value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l473_c953517ffb_10 = value_10
                _roots.scopes[-1].append(local_t2p_l473_c953517ffb_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l470_0dc2b312c2_3.get()
                value_13 = value_12 == "children"
                if value_13:
                    try:
                        value_14 = local_t2p_l473_c953517ffb_10
                        _roots.operands[0].append(value_14)
                        return value_14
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
                value_15 = local_t2p_l467_77efe3b9a4_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l473_c953517ffb_10
                if value_15 is None:
                    raise PortableFault(1, None)
                value_17 = value_15.invoke(value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l474_1c07885d0b_17 = value_17
                _roots.scopes[-1].append(local_t2p_l474_1c07885d0b_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l474_1c07885d0b_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_7dbcdaa0f0fa.fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l475_7e914a0058_21 = value_21
                _roots.scopes[-1].append(local_t2p_l475_7e914a0058_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l470_0dc2b312c2_3.get()
                value_24 = value_23 == "childElementCount"
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l475_7e914a0058_21
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = len(value_26.cells)
                        value_28 = int(value_27) & ((1 << 64) - 1)
                        value_29 = float(value_28)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_30)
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
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l474_1c07885d0b_17
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _stmt_stack[-1].append(value_33)
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l475_7e914a0058_21
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                value_41 = value_40 == 0.0
                if value_41:
                    value_43 = -(1.0)
                    value_42 = value_43
                else:
                    value_44 = local_t2p_l475_7e914a0058_21
                    if value_44 is None:
                        raise PortableFault(1, None)
                    value_45 = value_44.get()
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l470_0dc2b312c2_3.get()
                    value_47 = value_46 == "firstElementChild"
                    if value_47:
                        value_48 = 0.0
                    else:
                        value_49 = local_t2p_l475_7e914a0058_21
                        if value_49 is None:
                            raise PortableFault(1, None)
                        value_50 = value_49.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = len(value_50.cells)
                        value_52 = int(value_51) & ((1 << 64) - 1)
                        value_53 = float(value_52)
                        value_54 = value_53 - 1.0
                        value_48 = value_54
                    value_55 = value_48
                    if math.isnan(value_55):
                        value_55 = 0
                    elif math.isinf(value_55):
                        value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                    else:
                        value_55 = int(value_55)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    if value_56 < 0 or value_56 >= len(value_45.cells):
                        raise PortableFault(1, None)
                    value_57 = value_45.cells[value_56].get()
                    value_42 = value_57
                value_58 = _Cell(value_42)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_35, value_58)
                _stmt_stack[-1].append(value_59)
                _roots.operands[0].append(value_59)
                return value_59
            except (_Return, _Thrown) as _stmt_error:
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
