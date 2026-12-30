# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131 = False
def fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, local_t2p_l9117_229472ef2f_0, local_t2p_l9118_d24fc8cd11_1, local_t2p_l9119_a9e0f0da8a_2) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131"
    global _linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131, unit_ca9d0aa8d6b4
    if not _linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_c as unit_ca9d0aa8d6b4
        _linked_fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131 = True
    with state._heap.frame(state, (local_t2p_l9117_229472ef2f_0, local_t2p_l9118_d24fc8cd11_1, local_t2p_l9119_a9e0f0da8a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_4 = local_t2p_l9118_d24fc8cd11_1.get()
                local_t2p_l9120_70230548ed_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = local_t2p_l9119_a9e0f0da8a_2.get()
                local_t2p_l9121_6d8574a508_6 = value_6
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
                        value_8 = local_t2p_l9120_70230548ed_4
                        value_9 = local_t2p_l9121_6d8574a508_6
                        value_10 = value_8 < value_9
                        value_11 = value_10
                        if value_10:
                            value_12 = local_t2p_l9117_229472ef2f_0.get()
                            _stmt_stack[-1].append(value_12)
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l9120_70230548ed_4
                            value_15 = value_14
                            if math.isnan(value_15):
                                value_15 = 0
                            elif math.isinf(value_15):
                                value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                            else:
                                value_15 = int(value_15)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            if value_16 < 0 or value_16 >= len(value_13.cells):
                                raise PortableFault(1, None)
                            value_17 = value_13.cells[value_16].get()
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_18)
                            value_11 = value_19
                        value_20 = value_11
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_20:
                        break
                    try:
                        try:
                            value_21 = local_t2p_l9120_70230548ed_4
                            value_22 = value_21 + 1.0
                            local_t2p_l9120_70230548ed_4 = value_22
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
                while True:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l9121_6d8574a508_6
                        value_24 = local_t2p_l9120_70230548ed_4
                        value_25 = value_23 > value_24
                        value_26 = value_25
                        if value_25:
                            value_27 = local_t2p_l9117_229472ef2f_0.get()
                            _stmt_stack[-1].append(value_27)
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l9121_6d8574a508_6
                            value_30 = value_29 - 1.0
                            value_31 = value_30
                            if math.isnan(value_31):
                                value_31 = 0
                            elif math.isinf(value_31):
                                value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                            else:
                                value_31 = int(value_31)
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            if value_32 < 0 or value_32 >= len(value_28.cells):
                                raise PortableFault(1, None)
                            value_33 = value_28.cells[value_32].get()
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_ca9d0aa8d6b4.fn_t2p_rt_browser_style_ts_space_3951____0a58ba705d(state, value_34)
                            value_26 = value_35
                        value_36 = value_26
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_36:
                        break
                    try:
                        try:
                            value_37 = local_t2p_l9121_6d8574a508_6
                            value_38 = value_37 - 1.0
                            local_t2p_l9121_6d8574a508_6 = value_38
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
                value_39 = local_t2p_l9117_229472ef2f_0.get()
                _stmt_stack[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9120_70230548ed_4
                value_42 = value_41
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                value_44 = local_t2p_l9121_6d8574a508_6
                value_45 = value_44
                if math.isnan(value_45):
                    value_45 = 0
                elif math.isinf(value_45):
                    value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                else:
                    value_45 = int(value_45)
                value_46 = int(value_45) & ((1 << 64) - 1)
                if value_43 < 0 or value_46 < value_43 or value_46 > len(value_40.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_47 = _roots.keep(bytearray())
                for value_48 in range(value_43, value_46):
                    value_49 = _roots.keep(value_40.cells[value_48].get())
                    if not (0 <= value_49 <= 65535) or int(value_49) != value_49:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_50 = int(value_49)
                    value_47.append(value_50 & 255)
                    value_47.append(value_50 >> 8)
                try:
                    value_51 = value_47.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, local_t2p_l9202_e4241bcdf9_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9"
    with state._heap.frame(state, (local_t2p_l9202_e4241bcdf9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l9202_e4241bcdf9_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l9203_4d4bd5fe7e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l9203_4d4bd5fe7e_5)
                    value_8 = value_7
                local_t2p_l9204_396033fbe9_8 = value_8
                _roots.scopes[-1].append(local_t2p_l9204_396033fbe9_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l9204_396033fbe9_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 < 3.0
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l9204_396033fbe9_8
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = 0.0
                    if math.isnan(value_19):
                        value_19 = 0
                    elif math.isinf(value_19):
                        value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                    else:
                        value_19 = int(value_19)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    if value_20 < 0 or value_20 >= len(value_18.cells):
                        raise PortableFault(1, None)
                    value_21 = value_18.cells[value_20].get()
                    value_22 = value_21 != 45.0
                    value_16 = value_22
                value_23 = value_16
                if not value_16:
                    value_24 = local_t2p_l9204_396033fbe9_8
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    _stmt_stack[-1].append(value_25)
                    value_26 = 1.0
                    if math.isnan(value_26):
                        value_26 = 0
                    elif math.isinf(value_26):
                        value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                    else:
                        value_26 = int(value_26)
                    value_27 = int(value_26) & ((1 << 64) - 1)
                    if value_27 < 0 or value_27 >= len(value_25.cells):
                        raise PortableFault(1, None)
                    value_28 = value_25.cells[value_27].get()
                    value_29 = value_28 != 45.0
                    value_23 = value_29
                if value_23:
                    try:
                        return False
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
                    local_t2p_l9205_dd642022c7_29 = 2.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_31 = local_t2p_l9205_dd642022c7_29
                            value_32 = local_t2p_l9204_396033fbe9_8
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = len(value_33.cells)
                            value_35 = int(value_34) & ((1 << 64) - 1)
                            value_36 = float(value_35)
                            value_37 = value_31 < value_36
                            value_38 = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_38:
                            break
                        try:
                            try:
                                value_39 = local_t2p_l9204_396033fbe9_8
                                if value_39 is None:
                                    raise PortableFault(1, None)
                                value_40 = value_39.get()
                                value_41 = local_t2p_l9205_dd642022c7_29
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
                                local_t2p_l9206_e58c0e8821_44 = value_44
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l9206_e58c0e8821_44
                                value_47 = value_46 != 45.0
                                value_48 = value_47
                                if value_47:
                                    value_49 = local_t2p_l9206_e58c0e8821_44
                                    value_50 = value_49 != 95.0
                                    value_48 = value_50
                                value_51 = value_48
                                if value_48:
                                    value_52 = local_t2p_l9206_e58c0e8821_44
                                    value_53 = value_52 >= 48.0
                                    value_54 = value_53
                                    if value_53:
                                        value_55 = local_t2p_l9206_e58c0e8821_44
                                        value_56 = value_55 <= 57.0
                                        value_54 = value_56
                                    value_57 = not (value_54)
                                    value_51 = value_57
                                value_58 = value_51
                                if value_51:
                                    value_59 = local_t2p_l9206_e58c0e8821_44
                                    value_60 = value_59 >= 65.0
                                    value_61 = value_60
                                    if value_60:
                                        value_62 = local_t2p_l9206_e58c0e8821_44
                                        value_63 = value_62 <= 90.0
                                        value_61 = value_63
                                    value_64 = not (value_61)
                                    value_58 = value_64
                                value_65 = value_58
                                if value_58:
                                    value_66 = local_t2p_l9206_e58c0e8821_44
                                    value_67 = value_66 >= 97.0
                                    value_68 = value_67
                                    if value_67:
                                        value_69 = local_t2p_l9206_e58c0e8821_44
                                        value_70 = value_69 <= 122.0
                                        value_68 = value_70
                                    value_71 = not (value_68)
                                    value_65 = value_71
                                if value_65:
                                    try:
                                        return False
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
                                value_72 = local_t2p_l9205_dd642022c7_29
                                value_73 = value_72 + 1.0
                                local_t2p_l9205_dd642022c7_29 = value_73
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

def fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, local_t2p_l9362_5c8164e562_0, local_t2p_l9363_9a4f3c73b4_1) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57"
    with state._heap.frame(state, (local_t2p_l9362_5c8164e562_0, local_t2p_l9363_9a4f3c73b4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = -(1.0)
                local_t2p_l9364_ad752796d6_3 = value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9365_c750125466_4 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9366_5496d82736_5 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l9367_abe85eb6fb_6 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_8 = local_t2p_l9367_abe85eb6fb_6
                            value_9 = local_t2p_l9362_5c8164e562_0.get()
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
                                    value_16 = local_t2p_l9362_5c8164e562_0.get()
                                    if value_16 is None:
                                        raise PortableFault(1, None)
                                    value_17 = value_16.get()
                                    value_18 = local_t2p_l9367_abe85eb6fb_6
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
                                    local_t2p_l9368_35705989c4_21 = _roots.bind(_Cell(value_21))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_23 = local_t2p_l9368_35705989c4_21.get()
                                    _stmt_stack[-1].append(value_23)
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                                    value_26 = value_25 != ""
                                    if value_26:
                                        def value_27():
                                            nonlocal local_t2p_l9364_ad752796d6_3, local_t2p_l9365_c750125466_4, local_t2p_l9366_5496d82736_5, local_t2p_l9367_abe85eb6fb_6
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
                                        value_27()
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
                                        local_t2p_l9369_258011c99b_27 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_29 = local_t2p_l9369_258011c99b_27
                                                value_30 = local_t2p_l9368_35705989c4_21.get()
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
                                                def value_39():
                                                    nonlocal local_t2p_l9364_ad752796d6_3, local_t2p_l9365_c750125466_4, local_t2p_l9366_5496d82736_5, local_t2p_l9367_abe85eb6fb_6, local_t2p_l9369_258011c99b_27
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_40 = local_t2p_l9368_35705989c4_21.get()
                                                            if value_40 is None:
                                                                raise PortableFault(1, None)
                                                            value_41 = value_40.get()
                                                            value_42 = (value_41._fields[2].get() if value_41._addressed & (1 << 2) else value_41._fields[2])
                                                            if value_42 is None:
                                                                raise PortableFault(1, None)
                                                            value_43 = value_42.get()
                                                            value_44 = local_t2p_l9369_258011c99b_27
                                                            value_45 = value_44
                                                            if math.isnan(value_45):
                                                                value_45 = 0
                                                            elif math.isinf(value_45):
                                                                value_45 = ((1 << 64) - 1) if value_45 > 0 else 0
                                                            else:
                                                                value_45 = int(value_45)
                                                            value_46 = int(value_45) & ((1 << 64) - 1)
                                                            if value_46 < 0 or value_46 >= len(value_43.cells):
                                                                raise PortableFault(1, None)
                                                            value_47 = value_43.cells[value_46].get()
                                                            local_t2p_l9370_a6f1845056_47 = value_47
                                                            _roots.scopes[-1].append(local_t2p_l9370_a6f1845056_47)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_49 = local_t2p_l9370_a6f1845056_47
                                                            if value_49 is None:
                                                                raise PortableFault(1, None)
                                                            value_50 = value_49.get()
                                                            _stmt_stack[-1].append(value_50)
                                                            value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                                            value_52 = local_t2p_l9363_9a4f3c73b4_1.get()
                                                            value_53 = value_51 != value_52
                                                            value_54 = value_53
                                                            if not value_53:
                                                                value_55 = local_t2p_l9365_c750125466_4
                                                                value_56 = value_55
                                                                if value_55:
                                                                    value_57 = local_t2p_l9370_a6f1845056_47
                                                                    if value_57 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_58 = value_57.get()
                                                                    _stmt_stack[-1].append(value_58)
                                                                    value_59 = (value_58._fields[2].get() if value_58._addressed & (1 << 2) else value_58._fields[2])
                                                                    value_60 = not (value_59)
                                                                    value_56 = value_60
                                                                value_54 = value_56
                                                            value_61 = value_54
                                                            if not value_54:
                                                                value_62 = local_t2p_l9370_a6f1845056_47
                                                                if value_62 is None:
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_62.get()
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = (value_63._fields[2].get() if value_63._addressed & (1 << 2) else value_63._fields[2])
                                                                value_65 = local_t2p_l9365_c750125466_4
                                                                value_66 = value_64 == value_65
                                                                value_67 = value_66
                                                                if value_66:
                                                                    value_68 = local_t2p_l9368_35705989c4_21.get()
                                                                    _stmt_stack[-1].append(value_68)
                                                                    if value_68 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_69 = value_68.get()
                                                                    _stmt_stack[-1].append(value_69)
                                                                    value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                                                                    value_71 = local_t2p_l9364_ad752796d6_3
                                                                    value_72 = value_70 < value_71
                                                                    value_67 = value_72
                                                                value_61 = value_67
                                                            if value_61:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        try:
                                                            value_73 = local_t2p_l9370_a6f1845056_47
                                                            if value_73 is None:
                                                                raise PortableFault(1, None)
                                                            value_74 = value_73.get()
                                                            value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                                                            local_t2p_l9366_5496d82736_5 = value_75
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_76 = local_t2p_l9370_a6f1845056_47
                                                            if value_76 is None:
                                                                raise PortableFault(1, None)
                                                            value_77 = value_76.get()
                                                            value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                                                            local_t2p_l9365_c750125466_4 = value_78
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_79 = local_t2p_l9368_35705989c4_21.get()
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                                            local_t2p_l9364_ad752796d6_3 = value_81
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                value_39()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_82():
                                                    nonlocal local_t2p_l9364_ad752796d6_3, local_t2p_l9365_c750125466_4, local_t2p_l9366_5496d82736_5, local_t2p_l9367_abe85eb6fb_6, local_t2p_l9369_258011c99b_27
                                                    try:
                                                        value_83 = local_t2p_l9369_258011c99b_27
                                                        value_84 = value_83 + 1.0
                                                        local_t2p_l9369_258011c99b_27 = value_84
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_82()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_85 = local_t2p_l9367_abe85eb6fb_6
                                value_86 = value_85 + 1.0
                                local_t2p_l9367_abe85eb6fb_6 = value_86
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
                value_87 = local_t2p_l9366_5496d82736_5
                return value_87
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

_linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e = False
def fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e(state, local_t2p_l9424_ccaced7025_0, local_t2p_l9425_c9f090a6b3_1, local_t2p_l9426_309ce28906_2, local_t2p_l9427_e95af8c87a_3, local_t2p_l9428_467a5685fd_4) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e"
    global _linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e, unit_0e067794d24b, unit_79b938eedb28, unit_978244ecfe9e, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_computedToken_32_0b83e1292e = True
    with state._heap.frame(state, (local_t2p_l9424_ccaced7025_0, local_t2p_l9425_c9f090a6b3_1, local_t2p_l9426_309ce28906_2, local_t2p_l9427_e95af8c87a_3, local_t2p_l9428_467a5685fd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l9429_d3fe0a2a07_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l9429_d3fe0a2a07_6)
                    value_9 = value_8
                local_t2p_l9430_0c6f4c71c1_9 = value_9
                _roots.scopes[-1].append(local_t2p_l9430_0c6f4c71c1_9)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9431_8f6bd57582_10 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l9431_8f6bd57582_10
                            value_13 = local_t2p_l9426_309ce28906_2.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_20 = local_t2p_l9426_309ce28906_2.get()
                                    if value_20 is None:
                                        raise PortableFault(1, None)
                                    value_21 = value_20.get()
                                    value_22 = local_t2p_l9431_8f6bd57582_10
                                    value_23 = value_22
                                    if math.isnan(value_23):
                                        value_23 = 0
                                    elif math.isinf(value_23):
                                        value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                    else:
                                        value_23 = int(value_23)
                                    value_24 = int(value_23) & ((1 << 64) - 1)
                                    if value_24 < 0 or value_24 >= len(value_21.cells):
                                        raise PortableFault(1, None)
                                    value_25 = value_21.cells[value_24].get()
                                    local_t2p_l9432_7e84fb70c5_25 = value_25
                                    _roots.scopes[-1].append(local_t2p_l9432_7e84fb70c5_25)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_27 = local_t2p_l9432_7e84fb70c5_25
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                                    _stmt_stack[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.invoke()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_31 = local_t2p_l9432_7e84fb70c5_25
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l9424_ccaced7025_0.get()
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l9425_c9f090a6b3_1.get()
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l9427_e95af8c87a_3.get()
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l9432_7e84fb70c5_25
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinningAuthor_9_e811c4e963(state, value_34, value_38, value_40, value_42, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l9433_474d937c11_47 = _roots.bind(_Cell(value_47))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_49 = local_t2p_l9433_474d937c11_47.get()
                                    _stmt_stack[-1].append(value_49)
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                    value_52 = not (value_51)
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l9431_8f6bd57582_10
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
                                        value_53()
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
                                    value_54 = local_t2p_l9433_474d937c11_47.get()
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    value_56 = (value_55._fields[1].get() if value_55._addressed & (1 << 1) else value_55._fields[1])
                                    local_t2p_l9434_cf8294f16d_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l9434_cf8294f16d_56)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l9434_cf8294f16d_56
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l9433_474d937c11_47.get()
                                    _stmt_stack[-1].append(value_60)
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("value")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_59, value_63, value_64)
                                    local_t2p_l9435_c17af80c03_65 = value_65
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_67 = local_t2p_l9434_cf8294f16d_56
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l9434_cf8294f16d_56
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l9435_c17af80c03_65
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell("children")
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_70, value_72, value_73)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_68, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l9436_2e4dac4afd_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l9436_2e4dac4afd_76)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_78 = local_t2p_l9436_2e4dac4afd_76
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = len(value_79.cells)
                                    value_81 = int(value_80) & ((1 << 64) - 1)
                                    value_82 = float(value_81)
                                    value_83 = value_82 != 1.0
                                    if value_83:
                                        def value_84():
                                            nonlocal local_t2p_l9431_8f6bd57582_10, local_t2p_l9435_c17af80c03_65
                                            _stmt_stack.append([])
                                            try:
                                                value_85 = local_t2p_l9427_e95af8c87a_3.get()
                                                value_86 = "t2p: compound computed value needs a resolved expression: " + value_85
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_87)
                                                _stmt_stack[-1].append(value_88)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                return ("",)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_84()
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
                                try:
                                    value_89 = local_t2p_l9436_2e4dac4afd_76
                                    if value_89 is None:
                                        raise PortableFault(1, None)
                                    value_90 = value_89.get()
                                    value_91 = 0.0
                                    if math.isnan(value_91):
                                        value_91 = 0
                                    elif math.isinf(value_91):
                                        value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                    else:
                                        value_91 = int(value_91)
                                    value_92 = int(value_91) & ((1 << 64) - 1)
                                    if value_92 < 0 or value_92 >= len(value_90.cells):
                                        raise PortableFault(1, None)
                                    value_93 = value_90.cells[value_92].get()
                                    local_t2p_l9437_db25a523e2_93 = value_93
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l9434_cf8294f16d_56
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l9437_db25a523e2_93
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell("type")
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_96, value_98, value_99)
                                    local_t2p_l9438_0d1c73cc0d_100 = value_100
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_102 = local_t2p_l9438_0d1c73cc0d_100
                                    value_103 = value_102 == "Identifier"
                                    if value_103:
                                        value_105 = local_t2p_l9434_cf8294f16d_56
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l9437_db25a523e2_93
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell("name")
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_106, value_108, value_109)
                                        value_104 = value_110
                                    else:
                                        value_111 = local_t2p_l9434_cf8294f16d_56
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = local_t2p_l9437_db25a523e2_93
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell("value")
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_112, value_114, value_115)
                                        value_117 = local_t2p_l9438_0d1c73cc0d_100
                                        value_118 = value_117 == "Percentage"
                                        if value_118:
                                            value_119 = "%"
                                        else:
                                            value_120 = local_t2p_l9438_0d1c73cc0d_100
                                            value_121 = value_120 == "Dimension"
                                            if value_121:
                                                value_123 = local_t2p_l9434_cf8294f16d_56
                                                value_124 = _Cell(value_123)
                                                _stmt_stack[-1].append(value_124)
                                                value_125 = local_t2p_l9437_db25a523e2_93
                                                value_126 = _Cell(value_125)
                                                _stmt_stack[-1].append(value_126)
                                                value_127 = _Cell("unit")
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_124, value_126, value_127)
                                                value_122 = value_128
                                            else:
                                                value_122 = ""
                                            value_119 = value_122
                                        value_129 = value_116 + value_119
                                        value_104 = value_129
                                    local_t2p_l9439_b2fae1702a_129 = value_104
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_131 = local_t2p_l9433_474d937c11_47.get()
                                    if value_131 is None:
                                        raise PortableFault(1, None)
                                    value_132 = value_131.get()
                                    value_133 = (value_132._fields[3].get() if value_132._addressed & (1 << 3) else value_132._fields[3])
                                    local_t2p_l9440_4761dadaaf_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l9440_4761dadaaf_133)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_135 = local_t2p_l9430_0c6f4c71c1_9
                                    if value_135 is None:
                                        raise PortableFault(1, None)
                                    value_136 = value_135.get()
                                    _stmt_stack[-1].append(value_136)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_137 = local_t2p_l9440_4761dadaaf_133
                                            if value_137 is None:
                                                raise PortableFault(1, None)
                                            value_138 = value_137.get()
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                                            value_140 = value_139 * 1048576.0
                                            value_141 = local_t2p_l9440_4761dadaaf_133
                                            if value_141 is None:
                                                raise PortableFault(1, None)
                                            value_142 = value_141.get()
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = (value_142._fields[1].get() if value_142._addressed & (1 << 1) else value_142._fields[1])
                                            value_144 = value_143 * 1024.0
                                            value_145 = value_140 + value_144
                                            value_146 = local_t2p_l9440_4761dadaaf_133
                                            if value_146 is None:
                                                raise PortableFault(1, None)
                                            value_147 = value_146.get()
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = (value_147._fields[2].get() if value_147._addressed & (1 << 2) else value_147._fields[2])
                                            value_149 = value_145 + value_148
                                            def value_150():
                                                nonlocal local_t2p_l9431_8f6bd57582_10, local_t2p_l9435_c17af80c03_65, local_t2p_l9437_db25a523e2_93, local_t2p_l9438_0d1c73cc0d_100, local_t2p_l9439_b2fae1702a_129
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_151 = local_t2p_l9427_e95af8c87a_3.get()
                                                                value_152 = local_t2p_l9439_b2fae1702a_129
                                                                value_153 = local_t2p_l9433_474d937c11_47.get()
                                                                if value_153 is None:
                                                                    raise PortableFault(1, None)
                                                                value_154 = value_153.get()
                                                                value_155 = (value_154._fields[4].get() if value_154._addressed & (1 << 4) else value_154._fields[4])
                                                                value_156 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_Declaration_1647_ecb98acd84(value_151, value_152, value_155)
                                                                local_t2p_l9441_a66effaaac_156 = _roots.bind(_Cell(value_156))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_158 = _roots.keep(local_t2p_l9441_a66effaaac_156)
                                                            value_159 = value_158
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = _roots.keep(_Vector([value_160], 1))
                                                        local_t2p_l9442_72e1885945_161 = _roots.bind(_Cell(value_161))
                                                    value_163 = _roots.keep(local_t2p_l9442_72e1885945_161)
                                                    value_164 = value_163
                                                return value_164
                                            value_165 = _roots.keep(value_150())
                                            value_166 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_149, value_165))
                                            local_t2p_l9443_25a4ad8534_166 = _roots.bind(_Cell(value_166))
                                        value_168 = _roots.keep(local_t2p_l9443_25a4ad8534_166)
                                        value_169 = value_168
                                    value_170 = value_136.capacity
                                    try:
                                        value_136.cells.append(_Cell(value_169))
                                        value_171 = len(value_136.cells)
                                        value_136.capacity = value_170 if value_171 <= value_170 else max(value_171, max(1, value_170 * 2))
                                        if value_136.capacity != value_170:
                                            value_136.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_172 = local_t2p_l9431_8f6bd57582_10
                                value_173 = value_172 + 1.0
                                local_t2p_l9431_8f6bd57582_10 = value_173
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_174 = local_t2p_l9428_467a5685fd_4.get()
                _stmt_stack[-1].append(value_174)
                value_175 = local_t2p_l9426_309ce28906_2.get()
                _stmt_stack[-1].append(value_175)
                if value_175 is None:
                    raise PortableFault(1, None)
                value_176 = value_175.get()
                _stmt_stack[-1].append(value_176)
                value_177 = len(value_176.cells)
                value_178 = int(value_177) & ((1 << 64) - 1)
                value_179 = float(value_178)
                value_180 = value_179 > 0.0
                value_181 = value_180
                if value_180:
                    value_182 = local_t2p_l9426_309ce28906_2.get()
                    _stmt_stack[-1].append(value_182)
                    if value_182 is None:
                        raise PortableFault(1, None)
                    value_183 = value_182.get()
                    _stmt_stack[-1].append(value_183)
                    value_184 = 0.0
                    if math.isnan(value_184):
                        value_184 = 0
                    elif math.isinf(value_184):
                        value_184 = ((1 << 64) - 1) if value_184 > 0 else 0
                    else:
                        value_184 = int(value_184)
                    value_185 = int(value_184) & ((1 << 64) - 1)
                    if value_185 < 0 or value_185 >= len(value_183.cells):
                        raise PortableFault(1, None)
                    value_186 = value_183.cells[value_185].get()
                    _stmt_stack[-1].append(value_186)
                    if value_186 is None:
                        raise PortableFault(1, None)
                    value_187 = value_186.get()
                    _stmt_stack[-1].append(value_187)
                    value_188 = (value_187._fields[2].get() if value_187._addressed & (1 << 2) else value_187._fields[2])
                    _stmt_stack[-1].append(value_188)
                    if value_188 is None:
                        raise PortableFault(1, None)
                    value_189 = value_188.get()
                    _stmt_stack[-1].append(value_189)
                    value_190 = (value_189._fields[0].get() if value_189._addressed & (1 << 0) else value_189._fields[0])
                    value_181 = value_190
                if value_174 is None:
                    raise PortableFault(1, None)
                value_191 = value_174.invoke(value_181)
                _stmt_stack[-1].append(value_191)
                if value_191 is None:
                    raise PortableFault(1, None)
                value_192 = value_191.get()
                _stmt_stack[-1].append(value_192)
                value_193 = local_t2p_l9425_c9f090a6b3_1.get()
                value_194 = value_193
                if math.isnan(value_194):
                    value_194 = 0
                elif math.isinf(value_194):
                    value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                else:
                    value_194 = int(value_194)
                value_195 = int(value_194) & ((1 << 64) - 1)
                if value_195 < 0 or value_195 >= len(value_192.cells):
                    raise PortableFault(1, None)
                value_196 = value_192.cells[value_195].get()
                _stmt_stack[-1].append(value_196)
                local_t2p_l9444_3b5be87fe1_196 = value_196
                _roots.scopes[-1].append(local_t2p_l9444_3b5be87fe1_196)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l9445_82c035ebfe_197 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_199 = local_t2p_l9445_82c035ebfe_197
                            value_200 = local_t2p_l9444_3b5be87fe1_196
                            if value_200 is None:
                                raise PortableFault(1, None)
                            value_201 = value_200.get()
                            value_202 = len(value_201.cells)
                            value_203 = int(value_202) & ((1 << 64) - 1)
                            value_204 = float(value_203)
                            value_205 = value_199 < value_204
                            value_206 = value_205
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_206:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_207 = local_t2p_l9430_0c6f4c71c1_9
                                if value_207 is None:
                                    raise PortableFault(1, None)
                                value_208 = value_207.get()
                                _stmt_stack[-1].append(value_208)
                                value_209 = local_t2p_l9444_3b5be87fe1_196
                                if value_209 is None:
                                    raise PortableFault(1, None)
                                value_210 = value_209.get()
                                _stmt_stack[-1].append(value_210)
                                value_211 = local_t2p_l9445_82c035ebfe_197
                                value_212 = value_211
                                if math.isnan(value_212):
                                    value_212 = 0
                                elif math.isinf(value_212):
                                    value_212 = ((1 << 64) - 1) if value_212 > 0 else 0
                                else:
                                    value_212 = int(value_212)
                                value_213 = int(value_212) & ((1 << 64) - 1)
                                if value_213 < 0 or value_213 >= len(value_210.cells):
                                    raise PortableFault(1, None)
                                value_214 = value_210.cells[value_213].get()
                                _stmt_stack[-1].append(value_214)
                                value_215 = value_208.capacity
                                try:
                                    value_208.cells.append(_Cell(value_214))
                                    value_216 = len(value_208.cells)
                                    value_208.capacity = value_215 if value_216 <= value_215 else max(value_216, max(1, value_215 * 2))
                                    if value_208.capacity != value_215:
                                        value_208.owner = object()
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
                                value_217 = local_t2p_l9445_82c035ebfe_197
                                value_218 = value_217 + 1.0
                                local_t2p_l9445_82c035ebfe_197 = value_218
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
                value_219 = local_t2p_l9430_0c6f4c71c1_9
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = local_t2p_l9427_e95af8c87a_3.get()
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_220, value_222)
                return value_223
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02(state, local_t2p_l9658_8aa9122ae8_0, local_t2p_l9659_5f854d3999_1, local_t2p_l9660_582abd1e8a_2, local_t2p_l9661_84948dc3ea_3, local_t2p_l9662_79f93c8201_4) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02, unit_1b75432f32d2, unit_71732140551d, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_0 as unit_1b75432f32d2
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_30_b4d1726f02 = True
    with state._heap.frame(state, (local_t2p_l9658_8aa9122ae8_0, local_t2p_l9659_5f854d3999_1, local_t2p_l9660_582abd1e8a_2, local_t2p_l9661_84948dc3ea_3, local_t2p_l9662_79f93c8201_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = -(1.0)
                local_t2p_l9663_7548c6862e_6 = value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l9664_e24008852c_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_9 = local_t2p_l9664_e24008852c_7
                            value_10 = local_t2p_l9661_84948dc3ea_3.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = len(value_11.cells)
                            value_13 = int(value_12) & ((1 << 64) - 1)
                            value_14 = float(value_13)
                            value_15 = value_9 < value_14
                            value_16 = value_15
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_16:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l9658_8aa9122ae8_0.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l9659_5f854d3999_1.get()
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l9661_84948dc3ea_3.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l9664_e24008852c_7
                                value_24 = value_23
                                if math.isnan(value_24):
                                    value_24 = 0
                                elif math.isinf(value_24):
                                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                else:
                                    value_24 = int(value_24)
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                if value_25 < 0 or value_25 >= len(value_22.cells):
                                    raise PortableFault(1, None)
                                value_26 = value_22.cells[value_25].get()
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_71732140551d.fn_t2p_rt_browser_style_ts_surfaceSelector__7eda22b15c(state, value_18, value_20, value_27)
                                local_t2p_l9665_c6f5081782_28 = value_28
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_30 = local_t2p_l9665_c6f5081782_28
                                value_31 = local_t2p_l9663_7548c6862e_6
                                value_32 = value_30 > value_31
                                if value_32:
                                    try:
                                        value_33 = local_t2p_l9665_c6f5081782_28
                                        local_t2p_l9663_7548c6862e_6 = value_33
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
                                value_34 = local_t2p_l9664_e24008852c_7
                                value_35 = value_34 + 1.0
                                local_t2p_l9664_e24008852c_7 = value_35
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
                value_36 = local_t2p_l9663_7548c6862e_6
                value_37 = value_36 >= 0.0
                if value_37:
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l9660_582abd1e8a_2.get()
                        _stmt_stack[-1].append(value_38)
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        _stmt_stack[-1].append(value_39)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l9663_7548c6862e_6
                                value_41 = local_t2p_l9662_79f93c8201_4.get()
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(False)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_1b75432f32d2.fn_t2p_rt_browser_style_ts_surfaceBlock_245_a05186d885(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_SurfaceRule_2002_a6954b5378("", value_40, value_44))
                                local_t2p_l9666_f0333fcb70_45 = _roots.bind(_Cell(value_45))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l9666_f0333fcb70_45)
                            value_48 = value_47
                        value_49 = value_39.capacity
                        try:
                            value_39.cells.append(_Cell(value_48))
                            value_50 = len(value_39.cells)
                            value_39.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                            if value_39.capacity != value_49:
                                value_39.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286(state, local_t2p_l9686_4d44f280d7_0, local_t2p_l9687_5739d23c93_1, local_t2p_l9688_1c5dbbe921_2):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_36_5f92627286"
    with state._heap.frame(state, (local_t2p_l9686_4d44f280d7_0, local_t2p_l9687_5739d23c93_1, local_t2p_l9688_1c5dbbe921_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9686_4d44f280d7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l9687_5739d23c93_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_7 = value_4.invoke(value_6, "scroll-padding-top")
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
            return None
        except _Return as returned:
            return returned.value
