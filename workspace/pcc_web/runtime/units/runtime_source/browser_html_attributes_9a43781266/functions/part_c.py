# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847 = False
def fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l1_135d58562b_1.get()
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l2_2f5406a576_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l2_2f5406a576_5)
                    value_8 = value_7
                local_t2p_l3_4724bf89c3_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                while True:
                    try:
                        value_10 = local_t2p_l3_4724bf89c3_8.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = len(value_11.cells)
                        value_13 = int(value_12) & ((1 << 64) - 1)
                        value_14 = float(value_13)
                        value_15 = value_14 != 0.0
                        value_16 = value_15
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_16:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_17 = local_t2p_l3_4724bf89c3_8.get()
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_19 = local_t2p_l3_4724bf89c3_8.get()
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                value_21 = len(value_20.cells)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                value_23 = float(value_22)
                                value_24 = value_23 - 1.0
                                value_25 = value_24
                                if math.isnan(value_25):
                                    value_25 = 0
                                elif math.isinf(value_25):
                                    value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                else:
                                    value_25 = int(value_25)
                                value_26 = int(value_25) & ((1 << 64) - 1)
                                if value_26 < 0 or value_26 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_27 = value_18.cells[value_26].get()
                                local_t2p_l4_683efe3e44_27 = value_27
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l3_4724bf89c3_8.get()
                                _stmt_stack[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = len(value_30.cells)
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                value_33 = value_32 > 0
                                if value_33:
                                    _stmt_stack.append([])
                                    try:
                                        value_34 = local_t2p_l3_4724bf89c3_8.get()
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l3_4724bf89c3_8.get()
                                        _stmt_stack[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = len(value_36.cells)
                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                        value_39 = value_38 - 1
                                        value_40 = int(value_39) & ((1 << 64) - 1)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_34.get()
                                        _stmt_stack[-1].append(value_41)
                                        if value_40 < 0 or value_40 > len(value_41.cells):
                                            raise PortableFault(1, None)
                                        for value_42 in value_41.cells[value_40:]:
                                            value_42.clear()
                                        del value_41.cells[value_40:]
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_43 = local_t2p_l0_f2d30b3280_0.get()
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l4_683efe3e44_27
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_46, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l5_b0cb50bf84_49 = _roots.bind(_Cell(value_49))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_51 = local_t2p_l5_b0cb50bf84_49.get()
                                _stmt_stack[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                                value_54 = value_53 == "http://www.w3.org/1999/xhtml"
                                value_55 = value_54
                                if value_54:
                                    value_56 = local_t2p_l5_b0cb50bf84_49.get()
                                    _stmt_stack[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                                    value_59 = value_58 == "title"
                                    value_55 = value_59
                                if value_55:
                                    try:
                                        value_60 = local_t2p_l4_683efe3e44_27
                                        return value_60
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
                            with _roots.heap.statement_context:
                                try:
                                    value_61 = local_t2p_l5_b0cb50bf84_49.get()
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    value_63 = (value_62._fields[6].get() if value_62._addressed & (1 << 6) else value_62._fields[6])
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    value_65 = len(value_64.cells)
                                    value_66 = int(value_65) & ((1 << 64) - 1)
                                    value_67 = float(value_66)
                                    value_68 = value_67 - 1.0
                                    local_t2p_l6_67104717c4_68 = value_68
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_70 = local_t2p_l6_67104717c4_68
                                            value_71 = value_70 >= 0.0
                                            value_72 = value_71
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_72:
                                            break
                                        try:
                                            def value_73():
                                                nonlocal local_t2p_l4_683efe3e44_27, local_t2p_l6_67104717c4_68
                                                with _roots.heap.statement_context:
                                                    value_74 = local_t2p_l3_4724bf89c3_8.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = local_t2p_l5_b0cb50bf84_49.get()
                                                    _stmt_stack[-1].append(value_76)
                                                    if value_76 is None:
                                                        raise PortableFault(1, None)
                                                    value_77 = value_76.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = (value_77._fields[6].get() if value_77._addressed & (1 << 6) else value_77._fields[6])
                                                    _stmt_stack[-1].append(value_78)
                                                    if value_78 is None:
                                                        raise PortableFault(1, None)
                                                    value_79 = value_78.get()
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = local_t2p_l6_67104717c4_68
                                                    value_81 = value_80
                                                    if math.isnan(value_81):
                                                        value_81 = 0
                                                    elif math.isinf(value_81):
                                                        value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                                                    else:
                                                        value_81 = int(value_81)
                                                    value_82 = int(value_81) & ((1 << 64) - 1)
                                                    if value_82 < 0 or value_82 >= len(value_79.cells):
                                                        raise PortableFault(1, None)
                                                    value_83 = value_79.cells[value_82].get()
                                                    value_84 = value_75.capacity
                                                    try:
                                                        value_75.cells.append(_Cell(value_83))
                                                        value_85 = len(value_75.cells)
                                                        value_75.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                                                        if value_75.capacity != value_84:
                                                            value_75.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_73()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_86():
                                                nonlocal local_t2p_l4_683efe3e44_27, local_t2p_l6_67104717c4_68
                                                try:
                                                    value_87 = local_t2p_l6_67104717c4_68
                                                    value_88 = value_87 - 1.0
                                                    local_t2p_l6_67104717c4_68 = value_88
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_86()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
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
            try:
                value_89 = -(1.0)
                return value_89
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87(state, local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, local_t2p_l182_cadb927072_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87, unit_59335cdda90e
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_019eccfd87 = True
    with state._heap.frame(state, (local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, local_t2p_l182_cadb927072_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l180_1b5db7117d_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l181_d33c509333_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_dataKe_a68d6bb13e(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602, unit_557cc4ea44b0, unit_8be3088411c7, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_9d8ee05602 = True
    with state._heap.frame(state, (local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, local_t2p_l273_599ca134c8_2, local_t2p_l274_814c01004e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l271_bf8de92c10_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l273_599ca134c8_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_fd990e2114(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l275_13f950b6f8_9 = value_9
                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l275_13f950b6f8_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l273_599ca134c8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l272_de3e04135b_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_12, value_14, value_16)
                local_t2p_l276_55f02fefb6_17 = value_17
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l272_de3e04135b_1.get()
                value_20 = "Failed to execute 'querySelectorAll' on '" + value_19
                value_21 = value_20 + "': "
                local_t2p_l277_0aa4415d08_21 = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l274_814c01004e_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(1.0)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l277_0aa4415d08_21
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_24, value_25, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l275_13f950b6f8_9
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l275_13f950b6f8_9
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l276_55f02fefb6_17
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l274_814c01004e_3.get()
                _stmt_stack[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = 0.0
                if math.isnan(value_37):
                    value_37 = 0
                elif math.isinf(value_37):
                    value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                else:
                    value_37 = int(value_37)
                value_38 = int(value_37) & ((1 << 64) - 1)
                if value_38 < 0 or value_38 >= len(value_36.cells):
                    raise PortableFault(1, None)
                value_39 = value_36.cells[value_38].get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l277_0aa4415d08_21
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_40, value_42)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserQueryIndi_dd459a2207(state, value_32, value_34, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_30, value_47)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a(state, local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2, local_t2p_l350_8dda48208b_3) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_70984dea5a = True
    with state._heap.frame(state, (local_t2p_l347_8684e3be51_0, local_t2p_l348_5ae7dcd2e8_1, local_t2p_l349_5e2d6d5316_2, local_t2p_l350_8dda48208b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t2p: NamedNodeMap expando properties are not admitted")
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21, unit_557cc4ea44b0, unit_d4a918f8e741, unit_ddc2b1196e06
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_0 as unit_ddc2b1196e06
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21 = True
    with state._heap.frame(state, (local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, local_t2p_l487_b0a398fc1c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l485_5c45851d91_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l486_cac44bebe9_1.get()
                _stmt_stack[-1].append(value_5)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_6 = value_4.invoke(value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l488_78b76163f2_6 = value_6
                _roots.scopes[-1].append(local_t2p_l488_78b76163f2_6)
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l489_42336b02b8_7 = "Failed to execute 'namedItem' on 'HTMLCollection': "
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l487_b0a398fc1c_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(1.0)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l489_42336b02b8_7
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_10, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l488_78b76163f2_6
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l488_78b76163f2_6
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l487_b0a398fc1c_2.get()
                _stmt_stack[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = 0.0
                if math.isnan(value_23):
                    value_23 = 0
                elif math.isinf(value_23):
                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                else:
                    value_23 = int(value_23)
                value_24 = int(value_23) & ((1 << 64) - 1)
                if value_24 < 0 or value_24 >= len(value_22.cells):
                    raise PortableFault(1, None)
                value_25 = value_22.cells[value_24].get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l489_42336b02b8_7
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_26, value_28)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ddc2b1196e06.fn_t2p_rt_browser_html_attributes_ts_namedE_c682b9aa58(state, value_20, value_30)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_18, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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
