# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955(state, local_t2p_l11193_3a33a9b3b3_0, local_t2p_l11194_b265d88584_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_eb04668955 = True
    with state._heap.frame(state, (local_t2p_l11193_3a33a9b3b3_0, local_t2p_l11194_b265d88584_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l11195_02f6e5dd62_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l11195_02f6e5dd62_2
                            value_5 = local_t2p_l11193_3a33a9b3b3_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_11:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_12 = local_t2p_l11194_b265d88584_1.get()
                                _stmt_stack[-1].append(value_12)
                                value_13 = _storage._copy_722c8d56560652(value_12, False)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = local_t2p_l11193_3a33a9b3b3_0.get()
                                _stmt_stack[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l11195_02f6e5dd62_2
                                value_18 = value_17
                                if math.isnan(value_18):
                                    value_18 = 0
                                elif math.isinf(value_18):
                                    value_18 = ((1 << 64) - 1) if value_18 > 0 else 0
                                else:
                                    value_18 = int(value_18)
                                value_19 = int(value_18) & ((1 << 64) - 1)
                                if value_19 < 0 or value_19 >= len(value_16.cells):
                                    raise PortableFault(1, None)
                                value_20 = value_16.cells[value_19].get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                                _stmt_stack[-1].append(value_22)
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_14, value_24)
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l11193_3a33a9b3b3_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = local_t2p_l11195_02f6e5dd62_2
                                        value_29 = value_28
                                        if math.isnan(value_29):
                                            value_29 = 0
                                        elif math.isinf(value_29):
                                            value_29 = ((1 << 64) - 1) if value_29 > 0 else 0
                                        else:
                                            value_29 = int(value_29)
                                        value_30 = int(value_29) & ((1 << 64) - 1)
                                        if value_30 < 0 or value_30 >= len(value_27.cells):
                                            raise PortableFault(1, None)
                                        value_31 = value_27.cells[value_30].get()
                                        _roots.operands[0].append(value_31)
                                        return value_31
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
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_32 = local_t2p_l11195_02f6e5dd62_2
                                value_33 = value_32 + 1.0
                                local_t2p_l11195_02f6e5dd62_2 = value_33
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
                value_34 = _Cell("Illegal invocation")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_34)
                _stmt_stack[-1].append(value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l11193_3a33a9b3b3_0.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = 0.0
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_39 < 0 or value_39 >= len(value_37.cells):
                    raise PortableFault(1, None)
                value_40 = value_37.cells[value_39].get()
                _roots.operands[0].append(value_40)
                return value_40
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b(state, local_t2p_l11257_a37ce9aaac_0, local_t2p_l11258_65cb27368a_1, local_t2p_l11259_a405f3ce27_2, local_t2p_l11260_fcd23e9822_3, local_t2p_l11261_b5170cb0ca_4, local_t2p_l11262_a74da7bf0c_5) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b, unit_8be3088411c7, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_2 as unit_8be3088411c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_fe6f323d3b = True
    with state._heap.frame(state, (local_t2p_l11257_a37ce9aaac_0, local_t2p_l11258_65cb27368a_1, local_t2p_l11259_a405f3ce27_2, local_t2p_l11260_fcd23e9822_3, local_t2p_l11261_b5170cb0ca_4, local_t2p_l11262_a74da7bf0c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l11263_2e00e15b48_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l11263_2e00e15b48_6
                            value_9 = local_t2p_l11259_a405f3ce27_2.get()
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
                                    value_16 = local_t2p_l11259_a405f3ce27_2.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l11263_2e00e15b48_6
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
                                    local_t2p_l11264_12a8ce88e0_21 = _roots.bind(_Cell(value_21))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l11265_de0f9b0f3c_22 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l11266_fca5411fe8_23 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l11267_14fdad0ebb_24 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_26 = local_t2p_l11267_14fdad0ebb_24
                                                value_27 = local_t2p_l11264_12a8ce88e0_21.get()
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
                                                    nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23, local_t2p_l11267_14fdad0ebb_24
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_37 = local_t2p_l11264_12a8ce88e0_21.get()
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                                                            if value_39 is None:
                                                                raise PortableFault(1, None)
                                                            value_40 = value_39.get()
                                                            value_41 = local_t2p_l11267_14fdad0ebb_24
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
                                                            local_t2p_l11268_2477662d20_44 = _roots.bind(_Cell(value_44))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_46 = local_t2p_l11262_a74da7bf0c_5.get()
                                                            if value_46 is None:
                                                                raise PortableFault(1, None)
                                                            value_47 = value_46.get()
                                                            value_48 = (value_47._fields[0].get() if value_47._addressed & (1 << 0) else value_47._fields[0])
                                                            local_t2p_l11269_9685cff30a_48 = value_48
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_50 = local_t2p_l11269_9685cff30a_48
                                                            value_51 = local_t2p_l11268_2477662d20_44.get()
                                                            if value_51 is None:
                                                                raise PortableFault(1, None)
                                                            value_52 = value_51.get()
                                                            value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                                            value_54 = value_50 == value_53
                                                            local_t2p_l11270_588752fd64_54 = value_54
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_56 = local_t2p_l11270_588752fd64_54
                                                                    value_57 = not (value_56)
                                                                    value_58 = value_57
                                                                    if value_57:
                                                                        value_59 = local_t2p_l11268_2477662d20_44.get()
                                                                        if value_59 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_60 = value_59.get()
                                                                        value_61 = (value_60._fields[1].get() if value_60._addressed & (1 << 1) else value_60._fields[1])
                                                                        value_58 = value_61
                                                                    value_62 = value_58
                                                                    if value_58:
                                                                        value_63 = local_t2p_l11269_9685cff30a_48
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
                                                                            local_t2p_l11271_d27ca19e89_65 = 0.0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_67 = local_t2p_l11271_d27ca19e89_65
                                                                                    value_68 = local_t2p_l11268_2477662d20_44.get()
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
                                                                                        value_77 = local_t2p_l11268_2477662d20_44.get()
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
                                                                                        value_81 = local_t2p_l11271_d27ca19e89_65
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
                                                                                        value_85 = local_t2p_l11269_9685cff30a_48
                                                                                        value_86 = value_84 == value_85
                                                                                        if value_86:
                                                                                            def value_87():
                                                                                                nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23, local_t2p_l11267_14fdad0ebb_24, local_t2p_l11269_9685cff30a_48, local_t2p_l11270_588752fd64_54, local_t2p_l11271_d27ca19e89_65
                                                                                                try:
                                                                                                    local_t2p_l11270_588752fd64_54 = True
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
                                                                                        value_88 = local_t2p_l11271_d27ca19e89_65
                                                                                        value_89 = value_88 + 1.0
                                                                                        local_t2p_l11271_d27ca19e89_65 = value_89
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
                                                                        value_90 = local_t2p_l11257_a37ce9aaac_0.get()
                                                                        _stmt_stack[-1].append(value_90)
                                                                        if value_90 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_91 = value_90.get()
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = (value_91._fields[0].get() if value_91._addressed & (1 << 0) else value_91._fields[0])
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = _Cell(value_92)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = local_t2p_l11269_9685cff30a_48
                                                                        value_95 = _Cell(value_94)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_93, value_95)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        if value_96 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_97 = value_96.get()
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = (value_97._fields[5].get() if value_97._addressed & (1 << 5) else value_97._fields[5])
                                                                        local_t2p_l11269_9685cff30a_48 = value_98
                                                                    with _roots.heap.statement_context:
                                                                        value_99 = local_t2p_l11269_9685cff30a_48
                                                                        value_100 = local_t2p_l11268_2477662d20_44.get()
                                                                        _stmt_stack[-1].append(value_100)
                                                                        if value_100 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_101 = value_100.get()
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                                                                        value_103 = value_99 == value_102
                                                                        if value_103:
                                                                            try:
                                                                                local_t2p_l11270_588752fd64_54 = True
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
                                                            value_104 = local_t2p_l11270_588752fd64_54
                                                            value_105 = not (value_104)
                                                            if value_105:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_106 = local_t2p_l11262_a74da7bf0c_5.get()
                                                            _stmt_stack[-1].append(value_106)
                                                            if value_106 is None:
                                                                raise PortableFault(1, None)
                                                            value_107 = value_106.get()
                                                            _stmt_stack[-1].append(value_107)
                                                            value_108 = (value_107._fields[1].get() if value_107._addressed & (1 << 1) else value_107._fields[1])
                                                            value_109 = value_108 == "childList"
                                                            if value_109:
                                                                with _roots.heap.statement_context:
                                                                    value_110 = local_t2p_l11268_2477662d20_44.get()
                                                                    _stmt_stack[-1].append(value_110)
                                                                    if value_110 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_111 = value_110.get()
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = (value_111._fields[1].get() if value_111._addressed & (1 << 1) else value_111._fields[1])
                                                                    value_113 = value_112
                                                                    if value_112:
                                                                        value_114 = local_t2p_l11262_a74da7bf0c_5.get()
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
                                                                                local_t2p_l11272_eb3f91e622_121 = 0.0
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                while True:
                                                                                    try:
                                                                                        value_123 = local_t2p_l11272_eb3f91e622_121
                                                                                        value_124 = local_t2p_l11262_a74da7bf0c_5.get()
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
                                                                                            value_133 = local_t2p_l11268_2477662d20_44.get()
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
                                                                                            value_137 = local_t2p_l11262_a74da7bf0c_5.get()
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
                                                                                            value_141 = local_t2p_l11272_eb3f91e622_121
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
                                                                                            value_147 = local_t2p_l11272_eb3f91e622_121
                                                                                            value_148 = value_147 + 1.0
                                                                                            local_t2p_l11272_eb3f91e622_121 = value_148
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
                                                                            value_149 = local_t2p_l11261_b5170cb0ca_4.get()
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = local_t2p_l11264_12a8ce88e0_21.get()
                                                                            _stmt_stack[-1].append(value_150)
                                                                            if value_149 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_151 = value_149.invoke(value_150)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_152 = local_t2p_l11268_2477662d20_44.get()
                                                                    _stmt_stack[-1].append(value_152)
                                                                    if value_152 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_153 = value_152.get()
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = (value_153._fields[2].get() if value_153._addressed & (1 << 2) else value_153._fields[2])
                                                                    if value_154:
                                                                        try:
                                                                            local_t2p_l11265_de0f9b0f3c_22 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_155 = local_t2p_l11262_a74da7bf0c_5.get()
                                                                    _stmt_stack[-1].append(value_155)
                                                                    if value_155 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_156 = value_155.get()
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = (value_156._fields[1].get() if value_156._addressed & (1 << 1) else value_156._fields[1])
                                                                    value_158 = value_157 == "characterData"
                                                                    value_159 = value_158
                                                                    if value_158:
                                                                        value_160 = local_t2p_l11268_2477662d20_44.get()
                                                                        _stmt_stack[-1].append(value_160)
                                                                        if value_160 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_161 = value_160.get()
                                                                        _stmt_stack[-1].append(value_161)
                                                                        value_162 = (value_161._fields[4].get() if value_161._addressed & (1 << 4) else value_161._fields[4])
                                                                        value_159 = value_162
                                                                    if value_159:
                                                                        try:
                                                                            local_t2p_l11265_de0f9b0f3c_22 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        try:
                                                                            value_163 = local_t2p_l11266_fca5411fe8_23
                                                                            value_164 = value_163
                                                                            if not value_163:
                                                                                value_165 = local_t2p_l11268_2477662d20_44.get()
                                                                                if value_165 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_166 = value_165.get()
                                                                                value_167 = (value_166._fields[6].get() if value_166._addressed & (1 << 6) else value_166._fields[6])
                                                                                value_164 = value_167
                                                                            local_t2p_l11266_fca5411fe8_23 = value_164
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_168 = local_t2p_l11262_a74da7bf0c_5.get()
                                                                            _stmt_stack[-1].append(value_168)
                                                                            if value_168 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_169 = value_168.get()
                                                                            _stmt_stack[-1].append(value_169)
                                                                            value_170 = (value_169._fields[1].get() if value_169._addressed & (1 << 1) else value_169._fields[1])
                                                                            value_171 = value_170 == "attributes"
                                                                            value_172 = value_171
                                                                            if value_171:
                                                                                value_173 = local_t2p_l11268_2477662d20_44.get()
                                                                                _stmt_stack[-1].append(value_173)
                                                                                if value_173 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_174 = value_173.get()
                                                                                _stmt_stack[-1].append(value_174)
                                                                                value_175 = (value_174._fields[3].get() if value_174._addressed & (1 << 3) else value_174._fields[3])
                                                                                value_172 = value_175
                                                                            if value_172:
                                                                                try:
                                                                                    value_176 = local_t2p_l11268_2477662d20_44.get()
                                                                                    if value_176 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_177 = value_176.get()
                                                                                    value_178 = (value_177._fields[7].get() if value_177._addressed & (1 << 7) else value_177._fields[7])
                                                                                    value_179 = not (value_178)
                                                                                    local_t2p_l11273_408898725e_179 = value_179
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    try:
                                                                                        local_t2p_l11274_7e47ccbcbc_180 = 0.0
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        while True:
                                                                                            try:
                                                                                                value_182 = local_t2p_l11274_7e47ccbcbc_180
                                                                                                value_183 = local_t2p_l11268_2477662d20_44.get()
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
                                                                                                    nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23, local_t2p_l11267_14fdad0ebb_24, local_t2p_l11269_9685cff30a_48, local_t2p_l11270_588752fd64_54, local_t2p_l11273_408898725e_179, local_t2p_l11274_7e47ccbcbc_180
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_193 = local_t2p_l11268_2477662d20_44.get()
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
                                                                                                        value_197 = local_t2p_l11274_7e47ccbcbc_180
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
                                                                                                        value_201 = local_t2p_l11262_a74da7bf0c_5.get()
                                                                                                        _stmt_stack[-1].append(value_201)
                                                                                                        if value_201 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_202 = value_201.get()
                                                                                                        _stmt_stack[-1].append(value_202)
                                                                                                        value_203 = (value_202._fields[2].get() if value_202._addressed & (1 << 2) else value_202._fields[2])
                                                                                                        value_204 = value_200 == value_203
                                                                                                        if value_204:
                                                                                                            try:
                                                                                                                local_t2p_l11273_408898725e_179 = True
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
                                                                                                    nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23, local_t2p_l11267_14fdad0ebb_24, local_t2p_l11269_9685cff30a_48, local_t2p_l11270_588752fd64_54, local_t2p_l11273_408898725e_179, local_t2p_l11274_7e47ccbcbc_180
                                                                                                    try:
                                                                                                        value_206 = local_t2p_l11274_7e47ccbcbc_180
                                                                                                        value_207 = value_206 + 1.0
                                                                                                        local_t2p_l11274_7e47ccbcbc_180 = value_207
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
                                                                                    value_208 = local_t2p_l11273_408898725e_179
                                                                                    if value_208:
                                                                                        try:
                                                                                            local_t2p_l11265_de0f9b0f3c_22 = True
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        try:
                                                                                            value_209 = local_t2p_l11266_fca5411fe8_23
                                                                                            value_210 = value_209
                                                                                            if not value_209:
                                                                                                value_211 = local_t2p_l11268_2477662d20_44.get()
                                                                                                if value_211 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_212 = value_211.get()
                                                                                                value_213 = (value_212._fields[5].get() if value_212._addressed & (1 << 5) else value_212._fields[5])
                                                                                                value_210 = value_213
                                                                                            local_t2p_l11266_fca5411fe8_23 = value_210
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
                                                    nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23, local_t2p_l11267_14fdad0ebb_24
                                                    try:
                                                        value_215 = local_t2p_l11267_14fdad0ebb_24
                                                        value_216 = value_215 + 1.0
                                                        local_t2p_l11267_14fdad0ebb_24 = value_216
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
                                    value_217 = local_t2p_l11265_de0f9b0f3c_22
                                    value_218 = not (value_217)
                                    if value_218:
                                        def value_219():
                                            nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23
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
                                    value_220 = local_t2p_l11258_65cb27368a_1.get()
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _storage._copy_722c8d56560652(value_220, False)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_222, value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell(value_225)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_226)
                                    _stmt_stack[-1].append(value_227)
                                    local_t2p_l11275_b044c08e33_227 = _roots.bind(_Cell(value_227))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            def value_229():
                                                nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_230 = local_t2p_l11262_a74da7bf0c_5.get()
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = local_t2p_l11257_a37ce9aaac_0.get()
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = local_t2p_l11262_a74da7bf0c_5.get()
                                                        _stmt_stack[-1].append(value_233)
                                                        if value_233 is None:
                                                            raise PortableFault(1, None)
                                                        value_234 = value_233.get()
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = (value_234._fields[4].get() if value_234._addressed & (1 << 4) else value_234._fields[4])
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = _Cell(value_235)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_232, value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = local_t2p_l11257_a37ce9aaac_0.get()
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell(value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = local_t2p_l11262_a74da7bf0c_5.get()
                                                        _stmt_stack[-1].append(value_240)
                                                        if value_240 is None:
                                                            raise PortableFault(1, None)
                                                        value_241 = value_240.get()
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = (value_241._fields[5].get() if value_241._addressed & (1 << 5) else value_241._fields[5])
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_8be3088411c7.fn_t2p_rt_browser_html_attributes_ts_jsBrow_c18d3f9f42(state, value_239, value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = local_t2p_l11266_fca5411fe8_23
                                                        if value_245:
                                                            value_247 = local_t2p_l11262_a74da7bf0c_5.get()
                                                            _stmt_stack[-1].append(value_247)
                                                            if value_247 is None:
                                                                raise PortableFault(1, None)
                                                            value_248 = value_247.get()
                                                            _stmt_stack[-1].append(value_248)
                                                            value_249 = (value_248._fields[3].get() if value_248._addressed & (1 << 3) else value_248._fields[3])
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = _storage._copy_722c8d56560652(value_249, False)
                                                            _stmt_stack[-1].append(value_250)
                                                            value_246 = value_250
                                                        else:
                                                            value_251 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_246 = value_251
                                                        value_252 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_RecordD_a72071e14a(value_230, value_237, value_244, value_246))
                                                        local_t2p_l11276_66f723b015_252 = _roots.bind(_Cell(value_252))
                                                    value_254 = _roots.keep(local_t2p_l11276_66f723b015_252)
                                                    value_255 = value_254
                                                return value_255
                                            value_256 = _roots.keep(value_229())
                                            value_257 = _Cell(value_256)
                                            _stmt_stack[-1].append(value_257)
                                            value_258 = _roots.keep(_Vector([value_257], 1))
                                            local_t2p_l11277_c915392560_258 = _roots.bind(_Cell(value_258))
                                        value_260 = _roots.keep(local_t2p_l11277_c915392560_258)
                                        value_261 = value_260
                                    local_t2p_l11278_bd9cbeb927_261 = _roots.bind(_Cell(value_261))
                                with _roots.heap.statement_context:
                                    value_263 = local_t2p_l11275_b044c08e33_227.get()
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _storage._read_tag_722c8d56560652(value_263, _roots.operands[-1])
                                    value_265 = value_264 == 7
                                    if value_265:
                                        def value_266():
                                            nonlocal local_t2p_l11263_2e00e15b48_6, local_t2p_l11265_de0f9b0f3c_22, local_t2p_l11266_fca5411fe8_23
                                            try:
                                                value_267 = None
                                                try:
                                                    value_269 = local_t2p_l11275_b044c08e33_227.get()
                                                    if value_269.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_270 = value_269._read(0)
                                                    if value_270 is None:
                                                        raise PortableFault(1, None)
                                                    value_271 = value_270.get()
                                                    value_268 = value_271
                                                except PortableFault as value_272:
                                                    value_267 = value_272
                                                    value_268 = None
                                                if value_267 is not None:
                                                    raise value_267
                                                value_268._cell(10).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            _stmt_stack.append([])
                                            try:
                                                value_273 = local_t2p_l11260_fcd23e9822_3.get()
                                                _stmt_stack[-1].append(value_273)
                                                value_274 = local_t2p_l11275_b044c08e33_227.get()
                                                _stmt_stack[-1].append(value_274)
                                                if value_274.tag != 7:
                                                    raise PortableFault(1, None)
                                                value_275 = value_274._read(0)
                                                _stmt_stack[-1].append(value_275)
                                                value_276 = local_t2p_l11278_bd9cbeb927_261.get()
                                                _stmt_stack[-1].append(value_276)
                                                if not isinstance(value_273, _WeakMap):
                                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                                value_273.check(state._heap, value_275, 1, "t2p: invalid weak-table handle")
                                                value_273.set_entry(value_275, value_276)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_266()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_277 = local_t2p_l11264_12a8ce88e0_21.get()
                                    _stmt_stack[-1].append(value_277)
                                    if value_277 is None:
                                        raise PortableFault(1, None)
                                    value_278 = value_277.get()
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = (value_278._fields[3].get() if value_278._addressed & (1 << 3) else value_278._fields[3])
                                    _stmt_stack[-1].append(value_279)
                                    if value_279 is None:
                                        raise PortableFault(1, None)
                                    value_280 = value_279.get()
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = local_t2p_l11275_b044c08e33_227.get()
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = _storage._copy_722c8d56560652(value_281, False)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = value_280.capacity
                                    try:
                                        value_280.cells.append(_Cell(value_282))
                                        value_284 = len(value_280.cells)
                                        value_280.capacity = value_283 if value_284 <= value_283 else max(value_284, max(1, value_283 * 2))
                                        if value_280.capacity != value_283:
                                            value_280.owner = object()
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
                                    value_285 = local_t2p_l11261_b5170cb0ca_4.get()
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = local_t2p_l11264_12a8ce88e0_21.get()
                                    _stmt_stack[-1].append(value_286)
                                    if value_285 is None:
                                        raise PortableFault(1, None)
                                    value_287 = value_285.invoke(value_286)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_288 = local_t2p_l11263_2e00e15b48_6
                                value_289 = value_288 + 1.0
                                local_t2p_l11263_2e00e15b48_6 = value_289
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228(state, local_t2p_l11297_99da22f137_0, local_t2p_l11298_d44f95e8ec_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_897a3d0228 = True
    with state._heap.frame(state, (local_t2p_l11297_99da22f137_0, local_t2p_l11298_d44f95e8ec_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l11299_f0d0df5516_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l11299_f0d0df5516_3)
                    value_6 = value_5
                local_t2p_l11300_14b7f81ad3_6 = value_6
                _roots.scopes[-1].append(local_t2p_l11300_14b7f81ad3_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l11298_d44f95e8ec_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l11297_99da22f137_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l11298_d44f95e8ec_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l11300_14b7f81ad3_6
                    if not isinstance(value_12, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_12.check(state._heap, value_14, 1, "t2p: invalid weak-table handle")
                    value_16 = _roots.keep(value_12.entries.get(id(value_14)))
                    if value_16 is None:
                        value_17 = value_15
                    else:
                        value_17 = value_16[1]
                    value_18 = _roots.keep(value_17)
                    value_11 = value_18
                else:
                    value_19 = local_t2p_l11300_14b7f81ad3_6
                    value_11 = value_19
                local_t2p_l11301_5db87a4d73_19 = value_11
                _roots.scopes[-1].append(local_t2p_l11301_5db87a4d73_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l11301_5db87a4d73_19
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _stmt_stack[-1].append(value_22)
                value_23 = len(value_22.cells)
                value_24 = int(value_23) & ((1 << 64) - 1)
                value_25 = float(value_24)
                value_26 = value_25 == 0.0
                if value_26:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_27)
                        _stmt_stack[-1].append(value_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_29 = local_t2p_l11301_5db87a4d73_19
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = 0.0
                if math.isnan(value_31):
                    value_31 = 0
                elif math.isinf(value_31):
                    value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                else:
                    value_31 = int(value_31)
                value_32 = int(value_31) & ((1 << 64) - 1)
                if value_32 < 0 or value_32 >= len(value_30.cells):
                    raise PortableFault(1, None)
                value_33 = value_30.cells[value_32].get()
                _roots.operands[0].append(value_33)
                return value_33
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e(state, local_t2p_l11358_69add2dbb1_0, local_t2p_l11359_86018a9ba6_1, local_t2p_l11360_cefeb1f833_2, local_t2p_l11361_d44065d6cd_3, local_t2p_l11362_859bfc3399_4, local_t2p_l11363_f04f7ea33e_5, local_t2p_l11364_7144a02d9d_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_bae0cbf74e = True
    with state._heap.frame(state, (local_t2p_l11358_69add2dbb1_0, local_t2p_l11359_86018a9ba6_1, local_t2p_l11360_cefeb1f833_2, local_t2p_l11361_d44065d6cd_3, local_t2p_l11362_859bfc3399_4, local_t2p_l11363_f04f7ea33e_5, local_t2p_l11364_7144a02d9d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_8 = local_t2p_l11360_cefeb1f833_2.get()
                local_t2p_l11365_a152d43114_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_10 = local_t2p_l11365_a152d43114_8
                        value_11 = value_10 > 0.0
                        value_12 = value_11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_12:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l11358_69add2dbb1_0.get()
                            _stmt_stack[-1].append(value_13)
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            _stmt_stack[-1].append(value_14)
                            value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l11365_a152d43114_8
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_16, value_18)
                            _stmt_stack[-1].append(value_19)
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                            local_t2p_l11365_a152d43114_8 = value_21
                        except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l11365_a152d43114_8
                value_23 = value_22 < 0.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Cell(0.0)
                                value_25 = _Cell(0.0)
                                value_26 = _Vector([value_24, value_25], 2)
                                local_t2p_l11366_9460d72738_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l11366_9460d72738_26)
                            value_29 = value_28
                        _roots.operands[0].append(value_29)
                        return value_29
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l11359_86018a9ba6_1.get()
                _stmt_stack[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _stmt_stack[-1].append(value_31)
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                _stmt_stack[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l11359_86018a9ba6_1.get()
                _stmt_stack[-1].append(value_34)
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                _stmt_stack[-1].append(value_35)
                value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11360_cefeb1f833_2.get()
                value_38 = local_t2p_l11361_d44065d6cd_3.get()
                value_39 = local_t2p_l11362_859bfc3399_4.get()
                value_40 = local_t2p_l11363_f04f7ea33e_5.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_41 = value_36.invoke(value_37, value_38, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l11367_2f3feaa111_41 = value_41
                _roots.scopes[-1].append(local_t2p_l11367_2f3feaa111_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l11367_2f3feaa111_41
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _stmt_stack[-1].append(value_44)
                value_45 = len(value_44.cells)
                value_46 = int(value_45) & ((1 << 64) - 1)
                value_47 = float(value_46)
                value_48 = value_47 == 4.0
                if value_48:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l11364_7144a02d9d_6.get()
                        if value_49:
                            with _roots.heap.scope_context:
                                try:
                                    value_51 = local_t2p_l11367_2f3feaa111_41
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    value_53 = 2.0
                                    if math.isnan(value_53):
                                        value_53 = 0
                                    elif math.isinf(value_53):
                                        value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                    else:
                                        value_53 = int(value_53)
                                    value_54 = int(value_53) & ((1 << 64) - 1)
                                    if value_54 < 0 or value_54 >= len(value_52.cells):
                                        raise PortableFault(1, None)
                                    value_55 = value_52.cells[value_54].get()
                                    value_56 = _Cell(value_55)
                                    value_57 = local_t2p_l11367_2f3feaa111_41
                                    if value_57 is None:
                                        raise PortableFault(1, None)
                                    value_58 = value_57.get()
                                    value_59 = 3.0
                                    if math.isnan(value_59):
                                        value_59 = 0
                                    elif math.isinf(value_59):
                                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                    else:
                                        value_59 = int(value_59)
                                    value_60 = int(value_59) & ((1 << 64) - 1)
                                    if value_60 < 0 or value_60 >= len(value_58.cells):
                                        raise PortableFault(1, None)
                                    value_61 = value_58.cells[value_60].get()
                                    value_62 = _Cell(value_61)
                                    value_63 = _Vector([value_56, value_62], 2)
                                    local_t2p_l11368_a9eea3ebe7_63 = _roots.bind(_Cell(value_63))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_65 = _roots.keep(local_t2p_l11368_a9eea3ebe7_63)
                                value_66 = value_65
                            value_50 = value_66
                        else:
                            with _roots.heap.scope_context:
                                try:
                                    value_67 = local_t2p_l11367_2f3feaa111_41
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    value_69 = 0.0
                                    if math.isnan(value_69):
                                        value_69 = 0
                                    elif math.isinf(value_69):
                                        value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                                    else:
                                        value_69 = int(value_69)
                                    value_70 = int(value_69) & ((1 << 64) - 1)
                                    if value_70 < 0 or value_70 >= len(value_68.cells):
                                        raise PortableFault(1, None)
                                    value_71 = value_68.cells[value_70].get()
                                    value_72 = _Cell(value_71)
                                    value_73 = local_t2p_l11367_2f3feaa111_41
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    value_75 = 1.0
                                    if math.isnan(value_75):
                                        value_75 = 0
                                    elif math.isinf(value_75):
                                        value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                                    else:
                                        value_75 = int(value_75)
                                    value_76 = int(value_75) & ((1 << 64) - 1)
                                    if value_76 < 0 or value_76 >= len(value_74.cells):
                                        raise PortableFault(1, None)
                                    value_77 = value_74.cells[value_76].get()
                                    value_78 = _Cell(value_77)
                                    value_79 = _Vector([value_72, value_78], 2)
                                    local_t2p_l11369_90239776b2_79 = _roots.bind(_Cell(value_79))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = _roots.keep(local_t2p_l11369_90239776b2_79)
                                value_82 = value_81
                            value_50 = value_82
                        _roots.operands[0].append(value_50)
                        return value_50
                    except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l11364_7144a02d9d_6.get()
                value_84 = value_83
                if value_83:
                    value_85 = local_t2p_l11367_2f3feaa111_41
                    if value_85 is None:
                        raise PortableFault(1, None)
                    value_86 = value_85.get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = len(value_86.cells)
                    value_88 = int(value_87) & ((1 << 64) - 1)
                    value_89 = float(value_88)
                    value_90 = value_89 == 2.0
                    value_84 = value_90
                if value_84:
                    try:
                        value_91 = local_t2p_l11367_2f3feaa111_41
                        _roots.operands[0].append(value_91)
                        return value_91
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
                value_92 = _Cell("t2p: scroll position and extent require a measured scrollport")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_92)
                _stmt_stack[-1].append(value_93)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_94 = _Vector([], 0)
                        local_t2p_l11370_398f645a36_94 = _roots.bind(_Cell(value_94))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = _roots.keep(local_t2p_l11370_398f645a36_94)
                    value_97 = value_96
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609(state, local_t2p_l11380_7d7c62858a_0) -> float:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_51a7e47609 = True
    with state._heap.frame(state, (local_t2p_l11380_7d7c62858a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l11380_7d7c62858a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _storage._copy_722c8d56560652(value_2, False)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_4)
                local_t2p_l11381_8ef4d430ab_5 = value_5
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l11381_8ef4d430ab_5
                value_8 = local_t2p_l11381_8ef4d430ab_5
                value_9 = value_7 - value_8
                value_10 = value_9 == 0.0
                if value_10:
                    value_12 = local_t2p_l11381_8ef4d430ab_5
                    value_11 = value_12
                else:
                    value_11 = 0.0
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
