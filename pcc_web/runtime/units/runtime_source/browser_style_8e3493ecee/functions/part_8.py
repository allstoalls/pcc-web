# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3 = False
def fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3(state, local_t2p_l9122_7e26750d9b_0, local_t2p_l9123_b1c3c0c414_1) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3"
    global _linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3:
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3 = True
    with state._heap.frame(state, (local_t2p_l9122_7e26750d9b_0, local_t2p_l9123_b1c3c0c414_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9122_7e26750d9b_0.get()
                value_4 = value_3 == ""
                if value_4:
                    try:
                        return ""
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
                value_5 = local_t2p_l9123_b1c3c0c414_1.get()
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l9122_7e26750d9b_0.get()
                    value_8 = _Cell(value_7)
                    _stmt_stack[-1].append(value_8)
                    value_9 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_8)
                    value_10 = value_9 == "auto"
                    value_6 = value_10
                if value_6:
                    try:
                        return "auto"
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
                    try:
                        value_11 = local_t2p_l9122_7e26750d9b_0.get()
                        value_12 = value_11.encode('utf-16-le')
                        def value_13(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_14 = value_13(value_12)
                        local_t2p_l9124_dc9bec724a_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l9124_dc9bec724a_14)
                    value_17 = value_16
                local_t2p_l9125_a1038c3d5e_17 = value_17
                _roots.scopes[-1].append(local_t2p_l9125_a1038c3d5e_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l9125_a1038c3d5e_17
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = 0.0
                if math.isnan(value_21):
                    value_21 = 0
                elif math.isinf(value_21):
                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                else:
                    value_21 = int(value_21)
                value_22 = int(value_21) & ((1 << 64) - 1)
                if value_22 < 0 or value_22 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_23 = value_20.cells[value_22].get()
                value_24 = value_23 == 45.0
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l9125_a1038c3d5e_17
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
                    value_31 = value_30 == 43.0
                    value_25 = value_31
                if value_25:
                    value_32 = 1.0
                else:
                    value_32 = 0.0
                local_t2p_l9126_98e7124ee4_32 = value_32
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l9127_c1b70f93bd_33 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l9126_98e7124ee4_32
                value_36 = local_t2p_l9125_a1038c3d5e_17
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _stmt_stack[-1].append(value_37)
                value_38 = len(value_37.cells)
                value_39 = int(value_38) & ((1 << 64) - 1)
                value_40 = float(value_39)
                value_41 = value_35 >= value_40
                if value_41:
                    try:
                        return ""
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
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_42 = local_t2p_l9126_98e7124ee4_32
                            value_43 = local_t2p_l9125_a1038c3d5e_17
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            value_45 = len(value_44.cells)
                            value_46 = int(value_45) & ((1 << 64) - 1)
                            value_47 = float(value_46)
                            value_48 = value_42 < value_47
                            value_49 = value_48
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_49:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l9125_a1038c3d5e_17
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l9126_98e7124ee4_32
                                value_53 = value_52
                                if math.isnan(value_53):
                                    value_53 = 0
                                elif math.isinf(value_53):
                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                else:
                                    value_53 = int(value_53)
                                value_54 = int(value_53) & ((1 << 64) - 1)
                                if value_54 < 0 or value_54 >= len(value_51.cells):
                                    raise PortableFault(1, None)
                                value_55 = value_51.cells[value_54].get()
                                value_56 = value_55 < 48.0
                                value_57 = value_56
                                if not value_56:
                                    value_58 = local_t2p_l9125_a1038c3d5e_17
                                    if value_58 is None:
                                        raise PortableFault(1, None)
                                    value_59 = value_58.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l9126_98e7124ee4_32
                                    value_61 = value_60
                                    if math.isnan(value_61):
                                        value_61 = 0
                                    elif math.isinf(value_61):
                                        value_61 = ((1 << 64) - 1) if value_61 > 0 else 0
                                    else:
                                        value_61 = int(value_61)
                                    value_62 = int(value_61) & ((1 << 64) - 1)
                                    if value_62 < 0 or value_62 >= len(value_59.cells):
                                        raise PortableFault(1, None)
                                    value_63 = value_59.cells[value_62].get()
                                    value_64 = value_63 > 57.0
                                    value_57 = value_64
                                if value_57:
                                    try:
                                        return ""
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
                                value_65 = local_t2p_l9127_c1b70f93bd_33
                                value_66 = value_65 * 10.0
                                value_67 = local_t2p_l9125_a1038c3d5e_17
                                if value_67 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_67.get()
                                value_69 = local_t2p_l9126_98e7124ee4_32
                                value_70 = value_69
                                if math.isnan(value_70):
                                    value_70 = 0
                                elif math.isinf(value_70):
                                    value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                else:
                                    value_70 = int(value_70)
                                value_71 = int(value_70) & ((1 << 64) - 1)
                                if value_71 < 0 or value_71 >= len(value_68.cells):
                                    raise PortableFault(1, None)
                                value_72 = value_68.cells[value_71].get()
                                value_73 = value_66 + value_72
                                value_74 = value_73 - 48.0
                                local_t2p_l9127_c1b70f93bd_33 = value_74
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_75 = local_t2p_l9127_c1b70f93bd_33
                                value_76 = value_75 > 2147483647.0
                                if value_76:
                                    try:
                                        return ""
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
                                value_77 = local_t2p_l9126_98e7124ee4_32
                                value_78 = value_77 + 1.0
                                local_t2p_l9126_98e7124ee4_32 = value_78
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
                value_79 = local_t2p_l9127_c1b70f93bd_33
                value_80 = value_79 == 0.0
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l9123_b1c3c0c414_1.get()
                        if value_81:
                            value_82 = ""
                        else:
                            value_82 = "0"
                        return value_82
                    except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l9125_a1038c3d5e_17
                if value_83 is None:
                    raise PortableFault(1, None)
                value_84 = value_83.get()
                _stmt_stack[-1].append(value_84)
                value_85 = 0.0
                if math.isnan(value_85):
                    value_85 = 0
                elif math.isinf(value_85):
                    value_85 = ((1 << 64) - 1) if value_85 > 0 else 0
                else:
                    value_85 = int(value_85)
                value_86 = int(value_85) & ((1 << 64) - 1)
                if value_86 < 0 or value_86 >= len(value_84.cells):
                    raise PortableFault(1, None)
                value_87 = value_84.cells[value_86].get()
                value_88 = value_87 == 45.0
                if value_88:
                    value_89 = "-"
                else:
                    value_89 = ""
                with _roots.heap.scope_context:
                    try:
                        value_90 = local_t2p_l9127_c1b70f93bd_33
                        local_t2p_l9128_20fba87a27_90 = value_90
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = local_t2p_l9128_20fba87a27_90
                    value_93 = value_92 == 0.0
                    if value_93:
                        value_94 = "0"
                    else:
                        value_95 = local_t2p_l9128_20fba87a27_90
                        value_96 = _roots.keep(_t2p_float_text(value_95, 64, "Decimal"))
                        value_94 = value_96
                    value_97 = _roots.keep(value_94)
                value_98 = value_89 + value_97
                return value_98
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66 = False
def fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66(state, local_t2p_l9371_d19893773e_0, local_t2p_l9372_acab36129a_1, local_t2p_l9373_f58ababba0_2) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66"
    global _linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66, unit_42e4f92d4c43, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66 = True
    with state._heap.frame(state, (local_t2p_l9371_d19893773e_0, local_t2p_l9372_acab36129a_1, local_t2p_l9373_f58ababba0_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9372_acab36129a_1.get()
                value_5 = value_4 == ""
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l9372_acab36129a_1.get()
                    value_8 = value_7 == "transparent"
                    value_6 = value_8
                if value_6:
                    try:
                        return "rgba(0, 0, 0, 0)"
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
                    try:
                        value_9 = local_t2p_l9372_acab36129a_1.get()
                        value_10 = value_9.encode('utf-16-le')
                        def value_11(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_12 = value_11(value_10)
                        local_t2p_l9374_96f3dbb46d_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l9374_96f3dbb46d_12)
                    value_15 = value_14
                local_t2p_l9375_41e66e7521_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l9375_41e66e7521_15.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = len(value_18.cells)
                value_20 = int(value_19) & ((1 << 64) - 1)
                value_21 = float(value_20)
                value_22 = value_21 > 5.0
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l9375_41e66e7521_15.get()
                    _stmt_stack[-1].append(value_24)
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 0.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    value_28 = 4.0
                    if math.isnan(value_28):
                        value_28 = 0
                    elif math.isinf(value_28):
                        value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                    else:
                        value_28 = int(value_28)
                    value_29 = int(value_28) & ((1 << 64) - 1)
                    if value_27 < 0 or value_29 < value_27 or value_29 > len(value_25.cells):
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_30 = _roots.keep(bytearray())
                    for value_31 in range(value_27, value_29):
                        value_32 = _roots.keep(value_25.cells[value_31].get())
                        if not (0 <= value_32 <= 65535) or int(value_32) != value_32:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_33 = int(value_32)
                        value_30.append(value_33 & 255)
                        value_30.append(value_33 >> 8)
                    try:
                        value_34 = value_30.decode('utf-16-le')
                    except UnicodeDecodeError:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_35 = value_34 == "var("
                    value_23 = value_35
                value_36 = value_23
                if value_23:
                    value_37 = local_t2p_l9375_41e66e7521_15.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l9375_41e66e7521_15.get()
                    _stmt_stack[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = len(value_40.cells)
                    value_42 = int(value_41) & ((1 << 64) - 1)
                    value_43 = float(value_42)
                    value_44 = value_43 - 1.0
                    value_45 = value_44
                    if math.isnan(value_45):
                        value_45 = 0
                    elif math.isinf(value_45):
                        value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                    else:
                        value_45 = int(value_45)
                    value_46 = int(value_45) & ((1 << 64) - 1)
                    if value_46 < 0 or value_46 >= len(value_38.cells):
                        raise PortableFault(1, None)
                    value_47 = value_38.cells[value_46].get()
                    value_48 = value_47 == 41.0
                    value_36 = value_48
                if value_36:
                    try:
                        local_t2p_l9376_7452cb221f_48 = 4.0
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_50 = local_t2p_l9376_7452cb221f_48
                                value_51 = local_t2p_l9375_41e66e7521_15.get()
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                value_53 = len(value_52.cells)
                                value_54 = int(value_53) & ((1 << 64) - 1)
                                value_55 = float(value_54)
                                value_56 = value_55 - 1.0
                                value_57 = value_50 < value_56
                                value_58 = value_57
                                if value_57:
                                    value_59 = local_t2p_l9375_41e66e7521_15.get()
                                    if value_59 is None:
                                        raise PortableFault(1, None)
                                    value_60 = value_59.get()
                                    value_61 = local_t2p_l9376_7452cb221f_48
                                    value_62 = value_61
                                    if math.isnan(value_62):
                                        value_62 = 0
                                    elif math.isinf(value_62):
                                        value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                    else:
                                        value_62 = int(value_62)
                                    value_63 = int(value_62) & ((1 << 64) - 1)
                                    if value_63 < 0 or value_63 >= len(value_60.cells):
                                        raise PortableFault(1, None)
                                    value_64 = value_60.cells[value_63].get()
                                    value_65 = value_64 != 44.0
                                    value_58 = value_65
                                value_66 = value_58
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_66:
                                break
                            try:
                                try:
                                    value_67 = local_t2p_l9376_7452cb221f_48
                                    value_68 = value_67 + 1.0
                                    local_t2p_l9376_7452cb221f_48 = value_68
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
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l9375_41e66e7521_15.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(4.0)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l9376_7452cb221f_48
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_70, value_71, value_73)
                        local_t2p_l9377_ce864668a2_74 = value_74
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_76 = local_t2p_l9377_ce864668a2_74
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_77)
                        value_79 = not (value_78)
                        if value_79:
                            _stmt_stack.append([])
                            try:
                                value_80 = _Cell("t2p: unsupported CSS variable syntax")
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_80)
                                _stmt_stack[-1].append(value_81)
                            except (_Return, _Thrown) as _stmt_error:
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
                                return ""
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
                        try:
                            local_t2p_l9378_9405defc16_81 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_83 = local_t2p_l9378_9405defc16_81
                                    value_84 = local_t2p_l9373_f58ababba0_2.get()
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    value_86 = len(value_85.cells)
                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                    value_88 = float(value_87)
                                    value_89 = value_83 < value_88
                                    value_90 = value_89
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_90:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_91 = local_t2p_l9373_f58ababba0_2.get()
                                        _stmt_stack[-1].append(value_91)
                                        if value_91 is None:
                                            raise PortableFault(1, None)
                                        value_92 = value_91.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = local_t2p_l9378_9405defc16_81
                                        value_94 = value_93
                                        if math.isnan(value_94):
                                            value_94 = 0
                                        elif math.isinf(value_94):
                                            value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                        else:
                                            value_94 = int(value_94)
                                        value_95 = int(value_94) & ((1 << 64) - 1)
                                        if value_95 < 0 or value_95 >= len(value_92.cells):
                                            raise PortableFault(1, None)
                                        value_96 = value_92.cells[value_95].get()
                                        value_97 = local_t2p_l9377_ce864668a2_74
                                        value_98 = value_96 == value_97
                                        if value_98:
                                            def value_99():
                                                nonlocal local_t2p_l9376_7452cb221f_48, local_t2p_l9377_ce864668a2_74, local_t2p_l9378_9405defc16_81
                                                with _roots.heap.statement_context:
                                                    return ("rgba(0, 0, 0, 0)",)
                                            _forwarded = value_99()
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
                                        value_100 = local_t2p_l9378_9405defc16_81
                                        value_101 = value_100 + 1.0
                                        local_t2p_l9378_9405defc16_81 = value_101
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
                        value_102 = local_t2p_l9373_f58ababba0_2.get()
                        _stmt_stack[-1].append(value_102)
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_103 = value_102.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l9377_ce864668a2_74
                        value_105 = value_103.capacity
                        try:
                            value_103.cells.append(_Cell(value_104))
                            value_106 = len(value_103.cells)
                            value_103.capacity = value_105 if value_106 <= value_105 else max(value_106, max(1, value_105 * 2))
                            if value_103.capacity != value_105:
                                value_103.owner = object()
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
                        value_107 = local_t2p_l9371_d19893773e_0.get()
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l9377_ce864668a2_74
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_108, value_110)
                        local_t2p_l9379_13c95afd89_111 = value_111
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_113 = local_t2p_l9379_13c95afd89_111
                        value_114 = value_113 == ""
                        value_115 = value_114
                        if value_114:
                            value_116 = local_t2p_l9376_7452cb221f_48
                            value_117 = local_t2p_l9375_41e66e7521_15.get()
                            _stmt_stack[-1].append(value_117)
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117.get()
                            _stmt_stack[-1].append(value_118)
                            value_119 = len(value_118.cells)
                            value_120 = int(value_119) & ((1 << 64) - 1)
                            value_121 = float(value_120)
                            value_122 = value_121 - 1.0
                            value_123 = value_116 < value_122
                            value_115 = value_123
                        if value_115:
                            _stmt_stack.append([])
                            try:
                                value_124 = local_t2p_l9371_d19893773e_0.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = local_t2p_l9375_41e66e7521_15.get()
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = local_t2p_l9376_7452cb221f_48
                                value_129 = value_128 + 1.0
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = local_t2p_l9375_41e66e7521_15.get()
                                _stmt_stack[-1].append(value_131)
                                if value_131 is None:
                                    raise PortableFault(1, None)
                                value_132 = value_131.get()
                                _stmt_stack[-1].append(value_132)
                                value_133 = len(value_132.cells)
                                value_134 = int(value_133) & ((1 << 64) - 1)
                                value_135 = float(value_134)
                                value_136 = value_135 - 1.0
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_127, value_130, value_137)
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = local_t2p_l9373_f58ababba0_2.get()
                                _stmt_stack[-1].append(value_140)
                                value_141 = _Cell(value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66(state, value_125, value_139, value_141)
                                return value_142
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_143 = local_t2p_l9371_d19893773e_0.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l9379_13c95afd89_111
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l9373_f58ababba0_2.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = fn_t2p_rt_browser_style_ts_surfaceColor_286_46b6a31f66(state, value_144, value_146, value_148)
                        return value_149
                    except (_Return, _Thrown) as _stmt_error:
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
                value_150 = local_t2p_l9375_41e66e7521_15.get()
                _stmt_stack[-1].append(value_150)
                if value_150 is None:
                    raise PortableFault(1, None)
                value_151 = value_150.get()
                _stmt_stack[-1].append(value_151)
                value_152 = len(value_151.cells)
                value_153 = int(value_152) & ((1 << 64) - 1)
                value_154 = float(value_153)
                value_155 = value_154 == 4.0
                value_156 = value_155
                if not value_155:
                    value_157 = local_t2p_l9375_41e66e7521_15.get()
                    _stmt_stack[-1].append(value_157)
                    if value_157 is None:
                        raise PortableFault(1, None)
                    value_158 = value_157.get()
                    _stmt_stack[-1].append(value_158)
                    value_159 = len(value_158.cells)
                    value_160 = int(value_159) & ((1 << 64) - 1)
                    value_161 = float(value_160)
                    value_162 = value_161 == 7.0
                    value_156 = value_162
                value_163 = value_156
                if value_156:
                    value_164 = local_t2p_l9375_41e66e7521_15.get()
                    _stmt_stack[-1].append(value_164)
                    if value_164 is None:
                        raise PortableFault(1, None)
                    value_165 = value_164.get()
                    _stmt_stack[-1].append(value_165)
                    value_166 = 0.0
                    if math.isnan(value_166):
                        value_166 = 0
                    elif math.isinf(value_166):
                        value_166 = ((1 << 64) - 1) if value_166 > 0 else 0
                    else:
                        value_166 = int(value_166)
                    value_167 = int(value_166) & ((1 << 64) - 1)
                    if value_167 < 0 or value_167 >= len(value_165.cells):
                        raise PortableFault(1, None)
                    value_168 = value_165.cells[value_167].get()
                    value_169 = value_168 == 35.0
                    value_163 = value_169
                if value_163:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_170 = _Vector([], 0)
                                    local_t2p_l9380_edd2bb942e_170 = _roots.bind(_Cell(value_170))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_172 = _roots.keep(local_t2p_l9380_edd2bb942e_170)
                                value_173 = value_172
                            local_t2p_l9381_abab797461_173 = _roots.bind(_Cell(value_173))
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l9382_7b69abb03f_174 = 1.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_176 = local_t2p_l9382_7b69abb03f_174
                                        value_177 = local_t2p_l9375_41e66e7521_15.get()
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        value_179 = len(value_178.cells)
                                        value_180 = int(value_179) & ((1 << 64) - 1)
                                        value_181 = float(value_180)
                                        value_182 = value_176 < value_181
                                        value_183 = value_182
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_183:
                                        break
                                    try:
                                        def value_184():
                                            nonlocal local_t2p_l9382_7b69abb03f_174
                                            try:
                                                value_185 = local_t2p_l9375_41e66e7521_15.get()
                                                if value_185 is None:
                                                    raise PortableFault(1, None)
                                                value_186 = value_185.get()
                                                value_187 = local_t2p_l9382_7b69abb03f_174
                                                value_188 = value_187
                                                if math.isnan(value_188):
                                                    value_188 = 0
                                                elif math.isinf(value_188):
                                                    value_188 = ((1 << 64) - 1) if value_188 > 0 else 0
                                                else:
                                                    value_188 = int(value_188)
                                                value_189 = int(value_188) & ((1 << 64) - 1)
                                                if value_189 < 0 or value_189 >= len(value_186.cells):
                                                    raise PortableFault(1, None)
                                                value_190 = value_186.cells[value_189].get()
                                                local_t2p_l9383_733366895c_190 = value_190
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_192 = local_t2p_l9383_733366895c_190
                                                value_193 = value_192 >= 48.0
                                                value_194 = value_193
                                                if value_193:
                                                    value_195 = local_t2p_l9383_733366895c_190
                                                    value_196 = value_195 <= 57.0
                                                    value_194 = value_196
                                                if value_194:
                                                    value_198 = local_t2p_l9383_733366895c_190
                                                    value_199 = value_198 - 48.0
                                                    value_197 = value_199
                                                else:
                                                    value_200 = local_t2p_l9383_733366895c_190
                                                    value_201 = value_200 >= 65.0
                                                    value_202 = value_201
                                                    if value_201:
                                                        value_203 = local_t2p_l9383_733366895c_190
                                                        value_204 = value_203 <= 70.0
                                                        value_202 = value_204
                                                    if value_202:
                                                        value_206 = local_t2p_l9383_733366895c_190
                                                        value_207 = value_206 - 55.0
                                                        value_205 = value_207
                                                    else:
                                                        value_208 = local_t2p_l9383_733366895c_190
                                                        value_209 = value_208 >= 97.0
                                                        value_210 = value_209
                                                        if value_209:
                                                            value_211 = local_t2p_l9383_733366895c_190
                                                            value_212 = value_211 <= 102.0
                                                            value_210 = value_212
                                                        if value_210:
                                                            value_214 = local_t2p_l9383_733366895c_190
                                                            value_215 = value_214 - 87.0
                                                            value_213 = value_215
                                                        else:
                                                            value_216 = -(1.0)
                                                            value_213 = value_216
                                                        value_205 = value_213
                                                    value_197 = value_205
                                                local_t2p_l9384_aea3460940_216 = value_197
                                            with _roots.heap.statement_context:
                                                value_218 = local_t2p_l9384_aea3460940_216
                                                value_219 = value_218 < 0.0
                                                if value_219:
                                                    with _roots.heap.statement_context:
                                                        value_220 = _Cell("t2p: invalid computed color digit")
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_222 = local_t2p_l9375_41e66e7521_15.get()
                                                _stmt_stack[-1].append(value_222)
                                                if value_222 is None:
                                                    raise PortableFault(1, None)
                                                value_223 = value_222.get()
                                                _stmt_stack[-1].append(value_223)
                                                value_224 = len(value_223.cells)
                                                value_225 = int(value_224) & ((1 << 64) - 1)
                                                value_226 = float(value_225)
                                                value_227 = value_226 == 4.0
                                                if value_227:
                                                    with _roots.heap.statement_context:
                                                        value_228 = local_t2p_l9381_abab797461_173.get()
                                                        _stmt_stack[-1].append(value_228)
                                                        if value_228 is None:
                                                            raise PortableFault(1, None)
                                                        value_229 = value_228.get()
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = local_t2p_l9384_aea3460940_216
                                                        value_231 = value_230 * 17.0
                                                        value_232 = value_229.capacity
                                                        try:
                                                            value_229.cells.append(_Cell(value_231))
                                                            value_233 = len(value_229.cells)
                                                            value_229.capacity = value_232 if value_233 <= value_232 else max(value_233, max(1, value_232 * 2))
                                                            if value_229.capacity != value_232:
                                                                value_229.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_234 = local_t2p_l9382_7b69abb03f_174
                                                        if 2.0 == 0.0:
                                                            value_235 = float('nan')
                                                        else:
                                                            try:
                                                                value_235 = math.fmod(value_234, 2.0)
                                                            except ValueError:
                                                                value_235 = float('nan')
                                                        value_236 = value_235 == 1.0
                                                        if value_236:
                                                            with _roots.heap.statement_context:
                                                                value_237 = local_t2p_l9381_abab797461_173.get()
                                                                _stmt_stack[-1].append(value_237)
                                                                if value_237 is None:
                                                                    raise PortableFault(1, None)
                                                                value_238 = value_237.get()
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = local_t2p_l9384_aea3460940_216
                                                                value_240 = value_239 * 16.0
                                                                value_241 = value_238.capacity
                                                                try:
                                                                    value_238.cells.append(_Cell(value_240))
                                                                    value_242 = len(value_238.cells)
                                                                    value_238.capacity = value_241 if value_242 <= value_241 else max(value_242, max(1, value_241 * 2))
                                                                    if value_238.capacity != value_241:
                                                                        value_238.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        else:
                                                            try:
                                                                value_243 = None
                                                                try:
                                                                    value_245 = local_t2p_l9381_abab797461_173.get()
                                                                    if value_245 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_246 = value_245.get()
                                                                    value_244 = value_246
                                                                except PortableFault as value_247:
                                                                    value_243 = value_247
                                                                    value_244 = None
                                                                value_248 = local_t2p_l9381_abab797461_173.get()
                                                                if value_248 is None:
                                                                    raise PortableFault(1, None)
                                                                value_249 = value_248.get()
                                                                value_250 = len(value_249.cells)
                                                                value_251 = int(value_250) & ((1 << 64) - 1)
                                                                value_252 = float(value_251)
                                                                value_253 = value_252 - 1.0
                                                                value_254 = value_253
                                                                if math.isnan(value_254):
                                                                    value_254 = 0
                                                                elif math.isinf(value_254):
                                                                    value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                                                                else:
                                                                    value_254 = int(value_254)
                                                                value_255 = int(value_254) & ((1 << 64) - 1)
                                                                value_256 = local_t2p_l9381_abab797461_173.get()
                                                                if value_256 is None:
                                                                    raise PortableFault(1, None)
                                                                value_257 = value_256.get()
                                                                value_258 = local_t2p_l9381_abab797461_173.get()
                                                                if value_258 is None:
                                                                    raise PortableFault(1, None)
                                                                value_259 = value_258.get()
                                                                value_260 = len(value_259.cells)
                                                                value_261 = int(value_260) & ((1 << 64) - 1)
                                                                value_262 = float(value_261)
                                                                value_263 = value_262 - 1.0
                                                                value_264 = value_263
                                                                if math.isnan(value_264):
                                                                    value_264 = 0
                                                                elif math.isinf(value_264):
                                                                    value_264 = ((1 << 64) - 1) if value_264 > 0 else 0
                                                                else:
                                                                    value_264 = int(value_264)
                                                                value_265 = int(value_264) & ((1 << 64) - 1)
                                                                if value_265 < 0 or value_265 >= len(value_257.cells):
                                                                    raise PortableFault(1, None)
                                                                value_266 = value_257.cells[value_265].get()
                                                                value_267 = local_t2p_l9384_aea3460940_216
                                                                value_268 = value_266 + value_267
                                                                if value_243 is not None:
                                                                    raise value_243
                                                                if value_255 < 0 or value_255 >= len(value_244.cells):
                                                                    raise PortableFault(1, None)
                                                                value_244.cells[value_255].value = value_268
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                        value_184()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_269():
                                            nonlocal local_t2p_l9382_7b69abb03f_174
                                            try:
                                                value_270 = local_t2p_l9382_7b69abb03f_174
                                                value_271 = value_270 + 1.0
                                                local_t2p_l9382_7b69abb03f_174 = value_271
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_269()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_272 = local_t2p_l9381_abab797461_173.get()
                                    if value_272 is None:
                                        raise PortableFault(1, None)
                                    value_273 = value_272.get()
                                    value_274 = 0.0
                                    if math.isnan(value_274):
                                        value_274 = 0
                                    elif math.isinf(value_274):
                                        value_274 = ((1 << 64) - 1) if value_274 > 0 else 0
                                    else:
                                        value_274 = int(value_274)
                                    value_275 = int(value_274) & ((1 << 64) - 1)
                                    if value_275 < 0 or value_275 >= len(value_273.cells):
                                        raise PortableFault(1, None)
                                    value_276 = value_273.cells[value_275].get()
                                    local_t2p_l9385_62d075e9e6_276 = value_276
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_278 = local_t2p_l9385_62d075e9e6_276
                                value_279 = value_278 == 0.0
                                if value_279:
                                    value_280 = "0"
                                else:
                                    value_281 = local_t2p_l9385_62d075e9e6_276
                                    value_282 = _roots.keep(_t2p_float_text(value_281, 64, "Decimal"))
                                    value_280 = value_282
                                value_283 = _roots.keep(value_280)
                            value_284 = "rgb(" + value_283
                            value_285 = value_284 + ", "
                            with _roots.heap.scope_context:
                                try:
                                    value_286 = local_t2p_l9381_abab797461_173.get()
                                    if value_286 is None:
                                        raise PortableFault(1, None)
                                    value_287 = value_286.get()
                                    value_288 = 1.0
                                    if math.isnan(value_288):
                                        value_288 = 0
                                    elif math.isinf(value_288):
                                        value_288 = ((1 << 64) - 1) if value_288 > 0 else 0
                                    else:
                                        value_288 = int(value_288)
                                    value_289 = int(value_288) & ((1 << 64) - 1)
                                    if value_289 < 0 or value_289 >= len(value_287.cells):
                                        raise PortableFault(1, None)
                                    value_290 = value_287.cells[value_289].get()
                                    local_t2p_l9386_1d73256795_290 = value_290
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_292 = local_t2p_l9386_1d73256795_290
                                value_293 = value_292 == 0.0
                                if value_293:
                                    value_294 = "0"
                                else:
                                    value_295 = local_t2p_l9386_1d73256795_290
                                    value_296 = _roots.keep(_t2p_float_text(value_295, 64, "Decimal"))
                                    value_294 = value_296
                                value_297 = _roots.keep(value_294)
                            value_298 = value_285 + value_297
                            value_299 = value_298 + ", "
                            with _roots.heap.scope_context:
                                try:
                                    value_300 = local_t2p_l9381_abab797461_173.get()
                                    if value_300 is None:
                                        raise PortableFault(1, None)
                                    value_301 = value_300.get()
                                    value_302 = 2.0
                                    if math.isnan(value_302):
                                        value_302 = 0
                                    elif math.isinf(value_302):
                                        value_302 = ((1 << 64) - 1) if value_302 > 0 else 0
                                    else:
                                        value_302 = int(value_302)
                                    value_303 = int(value_302) & ((1 << 64) - 1)
                                    if value_303 < 0 or value_303 >= len(value_301.cells):
                                        raise PortableFault(1, None)
                                    value_304 = value_301.cells[value_303].get()
                                    local_t2p_l9387_5f4281d26f_304 = value_304
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_306 = local_t2p_l9387_5f4281d26f_304
                                value_307 = value_306 == 0.0
                                if value_307:
                                    value_308 = "0"
                                else:
                                    value_309 = local_t2p_l9387_5f4281d26f_304
                                    value_310 = _roots.keep(_t2p_float_text(value_309, 64, "Decimal"))
                                    value_308 = value_310
                                value_311 = _roots.keep(value_308)
                            value_312 = value_299 + value_311
                            value_313 = value_312 + ")"
                            return value_313
                        except (_Return, _Thrown) as _stmt_error:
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
                value_314 = local_t2p_l9372_acab36129a_1.get()
                value_315 = "t2p: computed background requires an additional color syntax: " + value_314
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_316)
                _stmt_stack[-1].append(value_317)
            except (_Return, _Thrown) as _stmt_error:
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
                return ""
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d(state, local_t2p_l9602_8135623cd4_0, local_t2p_l9603_8e1548b4e1_1, local_t2p_l9604_df8817e0bb_2, local_t2p_l9605_54236a7fdb_3) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d, unit_2287a2607fec, unit_6246d272c105, unit_978244ecfe9e, unit_98bdfc8f3ce0, unit_9d7bd3f8a7be, unit_c5fed1039dd5, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_7 as unit_2287a2607fec
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_16_4bb113dc0d = True
    with state._heap.frame(state, (local_t2p_l9602_8135623cd4_0, local_t2p_l9603_8e1548b4e1_1, local_t2p_l9604_df8817e0bb_2, local_t2p_l9605_54236a7fdb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l9604_df8817e0bb_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 4
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_2287a2607fec.fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_9 = local_t2p_l9604_df8817e0bb_2.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 4:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                value_11 = value_10 == "cssText"
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l9602_8135623cd4_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l9603_8e1548b4e1_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l9605_54236a7fdb_3.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_assignText_9761__bafbcda2a5(state, value_13, value_15, value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_20 = local_t2p_l9604_df8817e0bb_2.get()
                _stmt_stack[-1].append(value_20)
                if value_20.tag != 4:
                    raise PortableFault(1, None)
                value_21 = value_20._read(0)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_cssName_11753____a87eb0678c(state, value_22)
                local_t2p_l9606_a66965ca24_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l9606_a66965ca24_23
                value_26 = value_25 == "visibility"
                value_27 = value_26
                if not value_26:
                    value_28 = local_t2p_l9606_a66965ca24_23
                    value_29 = value_28 == "user-select"
                    value_27 = value_29
                value_30 = value_27
                if not value_27:
                    value_31 = local_t2p_l9606_a66965ca24_23
                    value_32 = value_31 == "white-space"
                    value_30 = value_32
                value_33 = value_30
                if not value_30:
                    value_34 = local_t2p_l9606_a66965ca24_23
                    value_35 = value_34 == "word-break"
                    value_33 = value_35
                value_36 = value_33
                if not value_33:
                    value_37 = local_t2p_l9606_a66965ca24_23
                    value_38 = value_37 == "scroll-behavior"
                    value_36 = value_38
                value_39 = value_36
                if not value_36:
                    value_40 = local_t2p_l9606_a66965ca24_23
                    value_41 = value_40 == "overflow-anchor"
                    value_39 = value_41
                value_42 = value_39
                if not value_39:
                    value_43 = local_t2p_l9606_a66965ca24_23
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_gridProperty_204_505c454f7b(state, value_44)
                    value_42 = value_45
                value_46 = value_42
                if not value_42:
                    value_47 = local_t2p_l9606_a66965ca24_23
                    value_48 = value_47 == "order"
                    value_46 = value_48
                value_49 = value_46
                if not value_46:
                    value_50 = local_t2p_l9606_a66965ca24_23
                    value_51 = value_50 == "color-scheme"
                    value_49 = value_51
                value_52 = value_49
                if not value_49:
                    value_53 = local_t2p_l9606_a66965ca24_23
                    value_54 = value_53 == "width"
                    value_52 = value_54
                value_55 = value_52
                if not value_52:
                    value_56 = local_t2p_l9606_a66965ca24_23
                    value_57 = value_56 == "height"
                    value_55 = value_57
                value_58 = value_55
                if not value_55:
                    value_59 = local_t2p_l9606_a66965ca24_23
                    value_60 = value_59 == "position"
                    value_58 = value_60
                value_61 = value_58
                if not value_58:
                    value_62 = local_t2p_l9606_a66965ca24_23
                    value_63 = value_62 == "overflow-x"
                    value_61 = value_63
                value_64 = value_61
                if not value_61:
                    value_65 = local_t2p_l9606_a66965ca24_23
                    value_66 = value_65 == "overflow-y"
                    value_64 = value_66
                value_67 = value_64
                if not value_64:
                    value_68 = local_t2p_l9606_a66965ca24_23
                    value_69 = value_68 == "display"
                    value_67 = value_69
                value_70 = value_67
                if not value_67:
                    value_71 = local_t2p_l9606_a66965ca24_23
                    value_72 = value_71 == "grid-template-columns"
                    value_70 = value_72
                value_73 = value_70
                if not value_70:
                    value_74 = local_t2p_l9606_a66965ca24_23
                    value_75 = value_74 == "grid-template-rows"
                    value_73 = value_75
                value_76 = value_73
                if not value_73:
                    value_77 = local_t2p_l9606_a66965ca24_23
                    value_78 = value_77 == "anchor-name"
                    value_76 = value_78
                value_79 = value_76
                if not value_76:
                    value_80 = local_t2p_l9606_a66965ca24_23
                    value_81 = value_80 == "position-anchor"
                    value_79 = value_81
                value_82 = value_79
                if not value_79:
                    value_83 = local_t2p_l9606_a66965ca24_23
                    value_84 = value_83 == "min-height"
                    value_82 = value_84
                value_85 = value_82
                if not value_82:
                    value_86 = local_t2p_l9606_a66965ca24_23
                    value_87 = value_86 == "max-height"
                    value_85 = value_87
                value_88 = value_85
                if not value_85:
                    value_89 = local_t2p_l9606_a66965ca24_23
                    value_90 = value_89 == "min-width"
                    value_88 = value_90
                value_91 = value_88
                if not value_88:
                    value_92 = local_t2p_l9606_a66965ca24_23
                    value_93 = value_92 == "max-width"
                    value_91 = value_93
                value_94 = value_91
                if not value_91:
                    value_95 = local_t2p_l9606_a66965ca24_23
                    value_96 = value_95 == "left"
                    value_94 = value_96
                value_97 = value_94
                if not value_94:
                    value_98 = local_t2p_l9606_a66965ca24_23
                    value_99 = value_98 == "right"
                    value_97 = value_99
                value_100 = value_97
                if not value_97:
                    value_101 = local_t2p_l9606_a66965ca24_23
                    value_102 = value_101 == "top"
                    value_100 = value_102
                value_103 = value_100
                if not value_100:
                    value_104 = local_t2p_l9606_a66965ca24_23
                    value_105 = value_104 == "bottom"
                    value_103 = value_105
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l9602_8135623cd4_0.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l9603_8e1548b4e1_1.get()
                        _stmt_stack[-1].append(value_108)
                        if value_108 is None:
                            raise PortableFault(1, None)
                        value_109 = value_108.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                        _stmt_stack[-1].append(value_110)
                        value_111 = _storage._copy_722c8d56560652(value_110, False)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("setProperty")
                        _stmt_stack[-1].append(value_113)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l9606_a66965ca24_23
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = local_t2p_l9605_54236a7fdb_3.get()
                                _stmt_stack[-1].append(value_118)
                                value_119 = _storage._copy_722c8d56560652(value_118, False)
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _roots.keep(_Vector([value_117, value_120], 2))
                                local_t2p_l9607_397345a6f1_121 = _roots.bind(_Cell(value_121))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l9607_397345a6f1_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_invoke_12871____90c2a282fe(state, value_107, value_112, value_113, value_125)
                        _stmt_stack[-1].append(value_126)
                    except (_Return, _Thrown) as _stmt_error:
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
                        return None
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
                value_127 = local_t2p_l9606_a66965ca24_23
                value_128 = "t2p: inline CSS declaration mutation needs its parser and activation owner: " + value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_129)
                _stmt_stack[-1].append(value_130)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945(state, local_t2p_l9692_d5fd143175_0, local_t2p_l9693_351ad3ab2c_1, local_t2p_l9694_d7cd46d49f_2, local_t2p_l9695_aab024753f_3, local_t2p_l9696_b7e6ac0d8c_4, local_t2p_l9697_229bc46a09_5, local_t2p_l9698_d01a0ed497_6):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945, unit_978244ecfe9e, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945 = True
    with state._heap.frame(state, (local_t2p_l9692_d5fd143175_0, local_t2p_l9693_351ad3ab2c_1, local_t2p_l9694_d7cd46d49f_2, local_t2p_l9695_aab024753f_3, local_t2p_l9696_b7e6ac0d8c_4, local_t2p_l9697_229bc46a09_5, local_t2p_l9698_d01a0ed497_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l9697_229bc46a09_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9695_aab024753f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_10, value_13)
                value_15 = not (value_14)
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_16)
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
                value_18 = local_t2p_l9694_d7cd46d49f_2.get()
                local_t2p_l9699_8ba86a4020_18 = value_18
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_20 = local_t2p_l9699_8ba86a4020_18
                        value_21 = value_20 > 0.0
                        value_22 = value_21
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_22:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l9693_351ad3ab2c_1.get()
                            _stmt_stack[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l9699_8ba86a4020_18
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_26, value_28)
                            _stmt_stack[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = (value_30._fields[5].get() if value_30._addressed & (1 << 5) else value_30._fields[5])
                            local_t2p_l9699_8ba86a4020_18 = value_31
                        except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l9699_8ba86a4020_18
                value_33 = value_32 < 0.0
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = _Cell("")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_34)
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
                value_36 = local_t2p_l9692_d5fd143175_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9694_d7cd46d49f_2.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_38 = value_36.invoke(value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l9700_988d5850b9_38 = value_38
                _roots.scopes[-1].append(local_t2p_l9700_988d5850b9_38)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l9700_988d5850b9_38
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = len(value_41.cells)
                value_43 = int(value_42) & ((1 << 64) - 1)
                value_44 = float(value_43)
                value_45 = value_44 != 1.0
                if value_45:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l9696_b7e6ac0d8c_4.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l9698_d01a0ed497_6.get()
                        value_49 = value_48
                        if math.isnan(value_49):
                            value_49 = 0
                        elif math.isinf(value_49):
                            value_49 = ((1 << 64) - 1) if value_49 > 0 else 0
                        else:
                            value_49 = int(value_49)
                        value_50 = int(value_49) & ((1 << 64) - 1)
                        if value_50 < 0 or value_50 >= len(value_47.cells):
                            raise PortableFault(1, None)
                        value_51 = value_47.cells[value_50].get()
                        value_52 = "t2p: computed length requires a measured CSS box: " + value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        _roots.operands[0].append(value_54)
                        return value_54
                    except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l9700_988d5850b9_38
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                value_57 = 0.0
                if math.isnan(value_57):
                    value_57 = 0
                elif math.isinf(value_57):
                    value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                else:
                    value_57 = int(value_57)
                value_58 = int(value_57) & ((1 << 64) - 1)
                if value_58 < 0 or value_58 >= len(value_56.cells):
                    raise PortableFault(1, None)
                value_59 = value_56.cells[value_58].get()
                local_t2p_l9701_7a8a13fd93_59 = value_59
                _roots.scopes[-1].append(local_t2p_l9701_7a8a13fd93_59)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l9698_d01a0ed497_6.get()
                value_62 = value_61 == 0.0
                if value_62:
                    value_64 = local_t2p_l9701_7a8a13fd93_59
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64.get()
                    _stmt_stack[-1].append(value_65)
                    value_66 = (value_65._fields[4].get() if value_65._addressed & (1 << 4) else value_65._fields[4])
                    value_63 = value_66
                else:
                    value_67 = local_t2p_l9698_d01a0ed497_6.get()
                    value_68 = value_67 == 1.0
                    if value_68:
                        value_70 = local_t2p_l9701_7a8a13fd93_59
                        if value_70 is None:
                            raise PortableFault(1, None)
                        value_71 = value_70.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = (value_71._fields[5].get() if value_71._addressed & (1 << 5) else value_71._fields[5])
                        value_69 = value_72
                    else:
                        value_73 = local_t2p_l9698_d01a0ed497_6.get()
                        value_74 = value_73 == 2.0
                        if value_74:
                            value_76 = local_t2p_l9701_7a8a13fd93_59
                            if value_76 is None:
                                raise PortableFault(1, None)
                            value_77 = value_76.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = (value_77._fields[6].get() if value_77._addressed & (1 << 6) else value_77._fields[6])
                            value_75 = value_78
                        else:
                            value_79 = local_t2p_l9698_d01a0ed497_6.get()
                            value_80 = value_79 == 3.0
                            if value_80:
                                value_82 = local_t2p_l9701_7a8a13fd93_59
                                if value_82 is None:
                                    raise PortableFault(1, None)
                                value_83 = value_82.get()
                                _stmt_stack[-1].append(value_83)
                                value_84 = (value_83._fields[7].get() if value_83._addressed & (1 << 7) else value_83._fields[7])
                                value_81 = value_84
                            else:
                                value_85 = local_t2p_l9701_7a8a13fd93_59
                                if value_85 is None:
                                    raise PortableFault(1, None)
                                value_86 = value_85.get()
                                _stmt_stack[-1].append(value_86)
                                value_87 = (value_86._fields[8].get() if value_86._addressed & (1 << 8) else value_86._fields[8])
                                value_81 = value_87
                            value_75 = value_81
                        value_69 = value_75
                    value_63 = value_69
                local_t2p_l9702_1da37b5e07_87 = value_63
            except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = local_t2p_l9702_1da37b5e07_87
                        local_t2p_l9703_d251da7b5e_89 = value_89
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = local_t2p_l9703_d251da7b5e_89
                    value_92 = value_91 == 0.0
                    if value_92:
                        value_93 = "0"
                    else:
                        value_94 = local_t2p_l9703_d251da7b5e_89
                        value_95 = _roots.keep(_t2p_float_text(value_94, 64, "Decimal"))
                        value_93 = value_95
                    value_96 = _roots.keep(value_93)
                value_97 = "" + value_96
                value_98 = value_97 + "px"
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_99)
                _stmt_stack[-1].append(value_100)
                _roots.operands[0].append(value_100)
                return value_100
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978(state, local_t2p_l9716_09108e29a6_0, local_t2p_l9717_d072180e87_1, local_t2p_l9718_e189d08fd9_2, local_t2p_l9719_49cc60a26a_3, local_t2p_l9720_56f23eb6d1_4, local_t2p_l9721_3536af5863_5, local_t2p_l9722_7fc1bc3de0_6, local_t2p_l9723_4d0cbfbeab_7, local_t2p_l9724_f2eb4bfcc8_8):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978, unit_1b75432f32d2, unit_232313f05355, unit_42e4f92d4c43, unit_51fda80c043a, unit_557cc4ea44b0, unit_978244ecfe9e, unit_98bdfc8f3ce0, unit_9c9d60352db0, unit_a3f5c78ce292, unit_abede5e06c06, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d4a918f8e741, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_f6a110660695
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_5 as unit_98bdfc8f3ce0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_3 as unit_abede5e06c06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_d as unit_f6a110660695
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_34_8908c4d978 = True
    with state._heap.frame(state, (local_t2p_l9716_09108e29a6_0, local_t2p_l9717_d072180e87_1, local_t2p_l9718_e189d08fd9_2, local_t2p_l9719_49cc60a26a_3, local_t2p_l9720_56f23eb6d1_4, local_t2p_l9721_3536af5863_5, local_t2p_l9722_7fc1bc3de0_6, local_t2p_l9723_4d0cbfbeab_7, local_t2p_l9724_f2eb4bfcc8_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9723_4d0cbfbeab_7.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                value_12 = value_11 != 0
                value_13 = value_12
                if value_12:
                    value_14 = local_t2p_l9723_4d0cbfbeab_7.get()
                    _stmt_stack[-1].append(value_14)
                    value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                    value_16 = value_15 != 1
                    value_13 = value_16
                value_17 = value_13
                if value_13:
                    value_18 = local_t2p_l9723_4d0cbfbeab_7.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = local_t2p_l9718_e189d08fd9_2.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_20, value_23)
                    value_25 = not (value_24)
                    value_17 = value_25
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_26 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        _roots.operands[0].append(value_27)
                        return value_27
                    except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l9724_f2eb4bfcc8_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("Failed to execute 'getComputedStyle' on 'Window': ")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_29, value_30, value_31)
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l9719_49cc60a26a_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9724_f2eb4bfcc8_8.get()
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
                value_40 = _storage._copy_722c8d56560652(value_39, False)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("Element")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_34, value_41, value_42)
                local_t2p_l9725_ef2ce5b6b1_43 = value_43
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l9724_f2eb4bfcc8_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(1.0)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l9726_08bf2b26a9_48 = value_48
                _roots.scopes[-1].append(local_t2p_l9726_08bf2b26a9_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l9726_08bf2b26a9_48
                value_51 = _storage._read_tag_722c8d56560652(value_50, _roots.operands[-1])
                value_52 = value_51 != 0
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l9726_08bf2b26a9_48
                    value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                    value_56 = value_55 != 1
                    value_53 = value_56
                value_57 = value_53
                if value_53:
                    value_58 = local_t2p_l9726_08bf2b26a9_48
                    value_59 = _storage._copy_722c8d56560652(value_58, False)
                    _stmt_stack[-1].append(value_59)
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = _Cell("")
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_60, value_61)
                    value_63 = value_62 != ""
                    value_57 = value_63
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_64 = _Cell("t2p: pseudo-element style needs its own render owner")
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        _roots.operands[0].append(value_65)
                        return value_65
                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l9719_49cc60a26a_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("CSSStyleDeclaration")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_67, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_71, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l9727_b953ab9487_76 = value_76
                _roots.scopes[-1].append(local_t2p_l9727_b953ab9487_76)
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l9727_b953ab9487_76
                value_79 = _storage._read_tag_722c8d56560652(value_78, _roots.operands[-1])
                value_80 = value_79 != 7
                if value_80:
                    _stmt_stack.append([])
                    try:
                        value_81 = _Cell("t2p: missing computed style object")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        _roots.operands[0].append(value_82)
                        return value_82
                    except (_Return, _Thrown) as _stmt_error:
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
                value_83 = None
                try:
                    value_85 = local_t2p_l9727_b953ab9487_76
                    if value_85.tag != 7:
                        raise PortableFault(1, None)
                    value_86 = value_85._read(0)
                    if value_86 is None:
                        raise PortableFault(1, None)
                    value_87 = value_86.get()
                    value_84 = value_87
                except PortableFault as value_88:
                    value_83 = value_88
                    value_84 = None
                if value_83 is not None:
                    raise value_83
                value_84._cell(10).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l9716_09108e29a6_0.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l9719_49cc60a26a_3.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l9725_ef2ce5b6b1_43
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l9727_b953ab9487_76
                value_96 = _storage._copy_722c8d56560652(value_95, False)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                def value_98(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_99 = capture0.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture1.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture2.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture3.get()
                        value_106 = _storage._copy_722c8d56560652(value_105, True)
                        value_107 = _Cell(value_106)
                        return value_98(value_100, value_102, value_104, value_107)
                    return _Function(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181, invoke, clone, state._function_code(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_35_84c07e7181), (state, capture0, capture1, capture2, capture3,))
                value_108 = _roots.keep(value_98(value_90, value_92, value_94, value_97))
                local_t2p_l9728_827aaf292b_108 = value_108
                _roots.scopes[-1].append(local_t2p_l9728_827aaf292b_108)
            except (_Return, _Thrown) as _stmt_error:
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
                value_110 = local_t2p_l9727_b953ab9487_76
                if value_110.tag != 7:
                    raise PortableFault(1, None)
                value_111 = value_110._read(0)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("backgroundColor")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell("get backgroundColor")
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(0.0)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l9728_827aaf292b_108
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                def value_118(capture0):
                    def invoke(argument1, argument2):
                        return unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_119 = capture0.get()
                        value_120 = value_119.clone() if value_119 is not None else None
                        value_121 = _Cell(value_120)
                        return value_118(value_121)
                    return _Function(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e, invoke, clone, state._function_code(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_9b252a2a4e), (state, capture0,))
                value_122 = _roots.keep(value_118(value_117))
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_114, value_115, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(True)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_112, value_113, value_125, value_127, value_128)
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l9716_09108e29a6_0.get()
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = local_t2p_l9719_49cc60a26a_3.get()
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l9720_56f23eb6d1_4.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l9725_ef2ce5b6b1_43
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l9727_b953ab9487_76
                value_139 = _storage._copy_722c8d56560652(value_138, False)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                def value_141(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_142 = capture0.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture1.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture2.get()
                        value_147 = value_146.clone() if value_146 is not None else None
                        value_148 = _Cell(value_147)
                        value_149 = capture3.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture4.get()
                        value_152 = _storage._copy_722c8d56560652(value_151, True)
                        value_153 = _Cell(value_152)
                        return value_141(value_143, value_145, value_148, value_150, value_153)
                    return _Function(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a, invoke, clone, state._function_code(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_997723429a), (state, capture0, capture1, capture2, capture3, capture4,))
                value_154 = _roots.keep(value_141(value_131, value_133, value_135, value_137, value_140))
                local_t2p_l9729_acd3e2fc73_154 = value_154
                _roots.scopes[-1].append(local_t2p_l9729_acd3e2fc73_154)
            except (_Return, _Thrown) as _stmt_error:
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
                value_156 = local_t2p_l9727_b953ab9487_76
                if value_156.tag != 7:
                    raise PortableFault(1, None)
                value_157 = value_156._read(0)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("visibility")
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell("get visibility")
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(0.0)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l9729_acd3e2fc73_154
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                def value_164(capture0):
                    def invoke(argument1, argument2):
                        return unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_165 = capture0.get()
                        value_166 = value_165.clone() if value_165 is not None else None
                        value_167 = _Cell(value_166)
                        return value_164(value_167)
                    return _Function(unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1, invoke, clone, state._function_code(unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_95650047d1), (state, capture0,))
                value_168 = _roots.keep(value_164(value_163))
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_160, value_161, value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(True)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_158, value_159, value_171, value_173, value_174)
            except (_Return, _Thrown) as _stmt_error:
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
                value_176 = local_t2p_l9727_b953ab9487_76
                if value_176.tag != 7:
                    raise PortableFault(1, None)
                value_177 = value_176._read(0)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("scrollPaddingTop")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("get scrollPaddingTop")
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(0.0)
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l9729_acd3e2fc73_154
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                def value_184(capture0):
                    def invoke(argument1, argument2):
                        return unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_185 = capture0.get()
                        value_186 = value_185.clone() if value_185 is not None else None
                        value_187 = _Cell(value_186)
                        return value_184(value_187)
                    return _Function(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286, invoke, clone, state._function_code(unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286), (state, capture0,))
                value_188 = _roots.keep(value_184(value_183))
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_180, value_181, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(True)
                _stmt_stack[-1].append(value_194)
                value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_178, value_179, value_191, value_193, value_194)
            except (_Return, _Thrown) as _stmt_error:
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
                value_196 = local_t2p_l9727_b953ab9487_76
                if value_196.tag != 7:
                    raise PortableFault(1, None)
                value_197 = value_196._read(0)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("scrollPaddingBottom")
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("get scrollPaddingBottom")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(0.0)
                _stmt_stack[-1].append(value_201)
                value_202 = local_t2p_l9729_acd3e2fc73_154
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                def value_204(capture0):
                    def invoke(argument1, argument2):
                        return unit_f6a110660695.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_205 = capture0.get()
                        value_206 = value_205.clone() if value_205 is not None else None
                        value_207 = _Cell(value_206)
                        return value_204(value_207)
                    return _Function(unit_f6a110660695.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0, invoke, clone, state._function_code(unit_f6a110660695.fn_t2p_rt_browser_style_ts_t2p_static_fn_36_c5dd6f45e0), (state, capture0,))
                value_208 = _roots.keep(value_204(value_203))
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_200, value_201, value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(True)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_198, value_199, value_211, value_213, value_214)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_216 = [_Cell(item) for item in ("paddingLeft", "paddingTop", "paddingRight", "paddingBottom", "columnGap",)]
                        value_217 = _Vector(value_216, 5)
                        local_t2p_l9730_23c1671c54_217 = _roots.bind(_Cell(value_217))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_219 = _roots.keep(local_t2p_l9730_23c1671c54_217)
                    value_220 = value_219
                local_t2p_l9731_f5599e465b_220 = value_220
                _roots.scopes[-1].append(local_t2p_l9731_f5599e465b_220)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_222 = [_Cell(item) for item in ("padding-left", "padding-top", "padding-right", "padding-bottom", "column-gap",)]
                        value_223 = _Vector(value_222, 5)
                        local_t2p_l9732_9997e04384_223 = _roots.bind(_Cell(value_223))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_225 = _roots.keep(local_t2p_l9732_9997e04384_223)
                    value_226 = value_225
                local_t2p_l9733_71af90a1df_226 = value_226
                _roots.scopes[-1].append(local_t2p_l9733_71af90a1df_226)
            except (_Return, _Thrown) as _stmt_error:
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
                value_228 = local_t2p_l9717_d072180e87_1.get()
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l9719_49cc60a26a_3.get()
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = local_t2p_l9725_ef2ce5b6b1_43
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = local_t2p_l9727_b953ab9487_76
                value_235 = _storage._copy_722c8d56560652(value_234, False)
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = local_t2p_l9733_71af90a1df_226
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                def value_239(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_240 = capture0.get()
                        value_241 = value_240.clone() if value_240 is not None else None
                        value_242 = _Cell(value_241)
                        value_243 = capture1.get()
                        value_244 = _Cell(value_243)
                        value_245 = capture2.get()
                        value_246 = _Cell(value_245)
                        value_247 = capture3.get()
                        value_248 = _storage._copy_722c8d56560652(value_247, True)
                        value_249 = _Cell(value_248)
                        value_250 = capture4.get()
                        value_251 = _Cell(value_250)
                        return value_239(value_242, value_244, value_246, value_249, value_251)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_37_a78fb24945), (state, capture0, capture1, capture2, capture3, capture4,))
                value_252 = _roots.keep(value_239(value_229, value_231, value_233, value_236, value_238))
                local_t2p_l9734_20abaf145d_252 = value_252
                _roots.scopes[-1].append(local_t2p_l9734_20abaf145d_252)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9735_17c59889e0_253 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_255 = local_t2p_l9735_17c59889e0_253
                            value_256 = local_t2p_l9731_f5599e465b_220
                            if value_256 is None:
                                raise PortableFault(1, None)
                            value_257 = value_256.get()
                            value_258 = len(value_257.cells)
                            value_259 = int(value_258) & ((1 << 64) - 1)
                            value_260 = float(value_259)
                            value_261 = value_255 < value_260
                            value_262 = value_261
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_262:
                            break
                        try:
                            try:
                                value_263 = local_t2p_l9735_17c59889e0_253
                                local_t2p_l9736_95a212f01a_263 = value_263
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_265 = local_t2p_l9727_b953ab9487_76
                                if value_265.tag != 7:
                                    raise PortableFault(1, None)
                                value_266 = value_265._read(0)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = local_t2p_l9731_f5599e465b_220
                                if value_268 is None:
                                    raise PortableFault(1, None)
                                value_269 = value_268.get()
                                _stmt_stack[-1].append(value_269)
                                value_270 = local_t2p_l9735_17c59889e0_253
                                value_271 = value_270
                                if math.isnan(value_271):
                                    value_271 = 0
                                elif math.isinf(value_271):
                                    value_271 = ((1 << 64) - 1) if value_271 > 0 else 0
                                else:
                                    value_271 = int(value_271)
                                value_272 = int(value_271) & ((1 << 64) - 1)
                                if value_272 < 0 or value_272 >= len(value_269.cells):
                                    raise PortableFault(1, None)
                                value_273 = value_269.cells[value_272].get()
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = local_t2p_l9731_f5599e465b_220
                                if value_275 is None:
                                    raise PortableFault(1, None)
                                value_276 = value_275.get()
                                _stmt_stack[-1].append(value_276)
                                value_277 = local_t2p_l9735_17c59889e0_253
                                value_278 = value_277
                                if math.isnan(value_278):
                                    value_278 = 0
                                elif math.isinf(value_278):
                                    value_278 = ((1 << 64) - 1) if value_278 > 0 else 0
                                else:
                                    value_278 = int(value_278)
                                value_279 = int(value_278) & ((1 << 64) - 1)
                                if value_279 < 0 or value_279 >= len(value_276.cells):
                                    raise PortableFault(1, None)
                                value_280 = value_276.cells[value_279].get()
                                value_281 = "get " + value_280
                                value_282 = _Cell(value_281)
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(0.0)
                                _stmt_stack[-1].append(value_283)
                                value_284 = local_t2p_l9734_20abaf145d_252
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                value_286 = local_t2p_l9736_95a212f01a_263
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                def value_288(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_289 = capture0.get()
                                        value_290 = value_289.clone() if value_289 is not None else None
                                        value_291 = _Cell(value_290)
                                        value_292 = capture1.get()
                                        value_293 = _Cell(value_292)
                                        return value_288(value_291, value_293)
                                    return _Function(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21, invoke, clone, state._function_code(unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_t2p_static_fn_37_f4104bcc21), (state, capture0, capture1,))
                                value_294 = _roots.keep(value_288(value_285, value_287))
                                value_295 = _Cell(value_294)
                                _stmt_stack[-1].append(value_295)
                                value_296 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_282, value_283, value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_298)
                                value_299 = _Cell(value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = _Cell(True)
                                _stmt_stack[-1].append(value_300)
                                value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_defineAccessor_34615____f828626676(state, value_267, value_274, value_297, value_299, value_300)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_302 = local_t2p_l9735_17c59889e0_253
                                value_303 = value_302 + 1.0
                                local_t2p_l9735_17c59889e0_253 = value_303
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
                value_304 = local_t2p_l9727_b953ab9487_76
                if value_304.tag != 7:
                    raise PortableFault(1, None)
                value_305 = value_304._read(0)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("getPropertyValue")
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell("getPropertyValue")
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(1.0)
                _stmt_stack[-1].append(value_309)
                value_310 = local_t2p_l9728_827aaf292b_108
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = local_t2p_l9729_acd3e2fc73_154
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = local_t2p_l9733_71af90a1df_226
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = local_t2p_l9734_20abaf145d_252
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                def value_318(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_319 = capture0.get()
                        value_320 = value_319.clone() if value_319 is not None else None
                        value_321 = _Cell(value_320)
                        value_322 = capture1.get()
                        value_323 = value_322.clone() if value_322 is not None else None
                        value_324 = _Cell(value_323)
                        value_325 = capture2.get()
                        value_326 = _Cell(value_325)
                        value_327 = capture3.get()
                        value_328 = value_327.clone() if value_327 is not None else None
                        value_329 = _Cell(value_328)
                        return value_318(value_321, value_324, value_326, value_329)
                    return _Function(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9, invoke, clone, state._function_code(unit_98bdfc8f3ce0.fn_t2p_rt_browser_style_ts_t2p_static_fn_38_40262913c9), (state, capture0, capture1, capture2, capture3,))
                value_330 = _roots.keep(value_318(value_311, value_313, value_315, value_317))
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_232313f05355.fn_t2p_rt_core_ts_jsFunctionWithArity_85005_efb709f128(state, value_308, value_309, value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(False)
                _stmt_stack[-1].append(value_334)
                value_335 = _Cell(True)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(True)
                _stmt_stack[-1].append(value_336)
                value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_defineData_32227____7455cbe8dd(state, value_306, value_307, value_333, value_334, value_335, value_336)
            except (_Return, _Thrown) as _stmt_error:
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
                value_338 = local_t2p_l9727_b953ab9487_76
                value_339 = _storage._copy_722c8d56560652(value_338, False)
                _roots.operands[0].append(value_339)
                return value_339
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
