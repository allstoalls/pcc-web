# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f = False
def fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f(state, local_t2p_l6731_e039867fe4_0, local_t2p_l6732_1f2bf46478_1) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f = True
    with state._heap.frame(state, (local_t2p_l6731_e039867fe4_0, local_t2p_l6732_1f2bf46478_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l6732_1f2bf46478_1.get()
                        value_4 = _Cell(value_3)
                        value_5 = _Vector([value_4], 1)
                        local_t2p_l6733_e0b60e0664_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l6733_e0b60e0664_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l6734_eecfc4451d_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_10 = local_t2p_l6734_eecfc4451d_8.get()
                        if value_10 is None:
                            raise PortableFault(1, None)
                        value_11 = value_10.get()
                        value_12 = len(value_11.cells)
                        value_13 = int(value_12) & ((1 << 64) - 1)
                        value_14 = float(value_13)
                        value_15 = value_14 != 0.0
                        value_16 = value_15
                    finally:
                        _roots.heap.poll()
                    if not value_16:
                        break
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_17 = local_t2p_l6734_eecfc4451d_8.get()
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                value_19 = local_t2p_l6734_eecfc4451d_8.get()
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
                                local_t2p_l6735_6cb48b2264_27 = value_27
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l6734_eecfc4451d_8.get()
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _roots.keep(len(value_30.cells))
                                value_32 = int(value_31) & ((1 << 64) - 1)
                                value_33 = value_32 > 0
                                if value_33:
                                    with _roots.heap.statement_context:
                                        value_34 = local_t2p_l6734_eecfc4451d_8.get()
                                        _roots.operands[-1].append(value_34)
                                        value_35 = local_t2p_l6734_eecfc4451d_8.get()
                                        _roots.operands[-1].append(value_35)
                                        if value_35 is None:
                                            raise PortableFault(1, None)
                                        value_36 = value_35.get()
                                        _roots.operands[-1].append(value_36)
                                        value_37 = _roots.keep(len(value_36.cells))
                                        value_38 = int(value_37) & ((1 << 64) - 1)
                                        value_39 = value_38 - 1
                                        value_40 = int(value_39) & ((1 << 64) - 1)
                                        if value_34 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_34.get()
                                        _roots.operands[-1].append(value_41)
                                        if value_40 < 0 or value_40 > len(value_41.cells):
                                            raise PortableFault(1, None)
                                        for value_42 in value_41.cells[value_40:]:
                                            value_42.clear()
                                        del value_41.cells[value_40:]
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_43 = local_t2p_l6731_e039867fe4_0.get()
                                _roots.operands[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l6735_6cb48b2264_27
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_46, value_48)
                                _roots.operands[-1].append(value_49)
                                local_t2p_l6736_4386d38628_49 = _roots.bind(_Cell(value_49))
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l6736_4386d38628_49.get()
                                _roots.operands[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _roots.operands[-1].append(value_52)
                                value_53 = (value_52._fields[3].get() if value_52._addressed & (1 << 3) else value_52._fields[3])
                                value_54 = value_53 == "http://www.w3.org/1999/xhtml"
                                value_55 = value_54
                                if value_54:
                                    value_56 = local_t2p_l6736_4386d38628_49.get()
                                    _roots.operands[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                                    value_59 = value_58 == "title"
                                    value_55 = value_59
                                if value_55:
                                    try:
                                        value_60 = local_t2p_l6735_6cb48b2264_27
                                        return value_60
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                try:
                                    value_61 = local_t2p_l6736_4386d38628_49.get()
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
                                    local_t2p_l6737_ec57f7d777_68 = value_68
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_70 = local_t2p_l6737_ec57f7d777_68
                                            value_71 = value_70 >= 0.0
                                            value_72 = value_71
                                        finally:
                                            _roots.heap.poll()
                                        if not value_72:
                                            break
                                        try:
                                            def value_73():
                                                nonlocal local_t2p_l6735_6cb48b2264_27, local_t2p_l6737_ec57f7d777_68
                                                with _roots.heap.statement_context:
                                                    value_74 = local_t2p_l6734_eecfc4451d_8.get()
                                                    _roots.operands[-1].append(value_74)
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    _roots.operands[-1].append(value_75)
                                                    value_76 = local_t2p_l6736_4386d38628_49.get()
                                                    _roots.operands[-1].append(value_76)
                                                    if value_76 is None:
                                                        raise PortableFault(1, None)
                                                    value_77 = value_76.get()
                                                    _roots.operands[-1].append(value_77)
                                                    value_78 = (value_77._fields[6].get() if value_77._addressed & (1 << 6) else value_77._fields[6])
                                                    _roots.operands[-1].append(value_78)
                                                    if value_78 is None:
                                                        raise PortableFault(1, None)
                                                    value_79 = value_78.get()
                                                    _roots.operands[-1].append(value_79)
                                                    value_80 = local_t2p_l6737_ec57f7d777_68
                                                    value_81 = _roots.keep(value_80)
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
                                                    value_84 = _roots.keep(value_75.capacity)
                                                    try:
                                                        value_75.cells.append(_Cell(value_83))
                                                        value_85 = _roots.keep(len(value_75.cells))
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
                                                nonlocal local_t2p_l6735_6cb48b2264_27, local_t2p_l6737_ec57f7d777_68
                                                try:
                                                    value_87 = local_t2p_l6737_ec57f7d777_68
                                                    value_88 = value_87 - 1.0
                                                    local_t2p_l6737_ec57f7d777_68 = value_88
                                                finally:
                                                    _roots.heap.poll()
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
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_html_attributes_ts_collap_bf00383e5a(state, local_t2p_l6738_d3a33f0bda_0) -> str:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_collap_bf00383e5a"
    with state._heap.frame(state, (local_t2p_l6738_d3a33f0bda_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l6738_d3a33f0bda_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l6739_0b9a91bdd3_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l6739_0b9a91bdd3_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l6740_31dbc6fa04_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l6741_0cdf7f602c_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    value_12 = _roots.keep(local_t2p_l6741_0cdf7f602c_10)
                    value_13 = _roots.keep(value_12)
                local_t2p_l6742_d0b0b8387d_13 = _roots.bind(_Cell(value_13))
            try:
                local_t2p_l6743_583437e1f1_14 = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6744_c3f0eb4586_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l6744_c3f0eb4586_15
                            value_18 = local_t2p_l6740_31dbc6fa04_8.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            try:
                                value_25 = local_t2p_l6740_31dbc6fa04_8.get()
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l6744_c3f0eb4586_15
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
                                local_t2p_l6745_cbaf797fd2_30 = value_30
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l6745_cbaf797fd2_30
                                value_33 = value_32 == 9.0
                                value_34 = value_33
                                if not value_33:
                                    value_35 = local_t2p_l6745_cbaf797fd2_30
                                    value_36 = value_35 == 10.0
                                    value_34 = value_36
                                value_37 = value_34
                                if not value_34:
                                    value_38 = local_t2p_l6745_cbaf797fd2_30
                                    value_39 = value_38 == 12.0
                                    value_37 = value_39
                                value_40 = value_37
                                if not value_37:
                                    value_41 = local_t2p_l6745_cbaf797fd2_30
                                    value_42 = value_41 == 13.0
                                    value_40 = value_42
                                value_43 = value_40
                                if not value_40:
                                    value_44 = local_t2p_l6745_cbaf797fd2_30
                                    value_45 = value_44 == 32.0
                                    value_43 = value_45
                                if value_43:
                                    try:
                                        value_46 = local_t2p_l6742_d0b0b8387d_13.get()
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        value_48 = len(value_47.cells)
                                        value_49 = int(value_48) & ((1 << 64) - 1)
                                        value_50 = float(value_49)
                                        value_51 = value_50 != 0.0
                                        local_t2p_l6743_583437e1f1_14 = value_51
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_52 = local_t2p_l6743_583437e1f1_14
                                if value_52:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l6742_d0b0b8387d_13.get()
                                        _roots.operands[-1].append(value_53)
                                        if value_53 is None:
                                            raise PortableFault(1, None)
                                        value_54 = value_53.get()
                                        _roots.operands[-1].append(value_54)
                                        value_55 = _roots.keep(value_54.capacity)
                                        try:
                                            value_54.cells.append(_Cell(32.0))
                                            value_56 = _roots.keep(len(value_54.cells))
                                            value_54.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                                            if value_54.capacity != value_55:
                                                value_54.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                else:
                                    pass
                            try:
                                local_t2p_l6743_583437e1f1_14 = False
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_57 = local_t2p_l6742_d0b0b8387d_13.get()
                                _roots.operands[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _roots.operands[-1].append(value_58)
                                value_59 = local_t2p_l6745_cbaf797fd2_30
                                value_60 = _roots.keep(value_58.capacity)
                                try:
                                    value_58.cells.append(_Cell(value_59))
                                    value_61 = _roots.keep(len(value_58.cells))
                                    value_58.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                    if value_58.capacity != value_60:
                                        value_58.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_62 = local_t2p_l6744_c3f0eb4586_15
                                value_63 = value_62 + 1.0
                                local_t2p_l6744_c3f0eb4586_15 = value_63
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_64 = local_t2p_l6742_d0b0b8387d_13.get()
                _roots.operands[-1].append(value_64)
                if value_64 is None:
                    raise PortableFault(1, None)
                value_65 = value_64.get()
                _roots.operands[-1].append(value_65)
                value_66 = _roots.keep(0.0)
                if math.isnan(value_66):
                    value_66 = 0
                elif math.isinf(value_66):
                    value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                else:
                    value_66 = int(value_66)
                value_67 = int(value_66) & ((1 << 64) - 1)
                value_68 = local_t2p_l6742_d0b0b8387d_13.get()
                _roots.operands[-1].append(value_68)
                if value_68 is None:
                    raise PortableFault(1, None)
                value_69 = value_68.get()
                _roots.operands[-1].append(value_69)
                value_70 = _roots.keep(len(value_69.cells))
                value_71 = int(value_70) & ((1 << 64) - 1)
                value_72 = float(value_71)
                value_73 = _roots.keep(value_72)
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
                    value_78 = _roots.keep(int(value_77))
                    value_75.append(value_78 & 255)
                    value_75.append(value_78 >> 8)
                try:
                    value_79 = value_75.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                return value_79
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_index__13b737155f = False
def fn_t2p_rt_browser_html_attributes_ts_index__13b737155f(state, local_t2p_l6746_6b84bc6a2c_0, local_t2p_l6747_e852400081_1) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_index__13b737155f"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_index__13b737155f, unit_557cc4ea44b0, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_index__13b737155f:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_index__13b737155f = True
    with state._heap.frame(state, (local_t2p_l6746_6b84bc6a2c_0, local_t2p_l6747_e852400081_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l6746_6b84bc6a2c_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l6747_e852400081_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("Element")
                _roots.operands[-1].append(value_8)
                value_9 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_4, value_7, value_8)
                local_t2p_l6748_0351210bed_9 = value_9
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6746_6b84bc6a2c_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l6748_0351210bed_9
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_14, value_16)
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[3].get() if value_18._addressed & (1 << 3) else value_18._fields[3])
                value_20 = value_19 != "http://www.w3.org/1999/xhtml"
                if value_20:
                    with _roots.heap.statement_context:
                        value_21 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_21)
                        _roots.operands[-1].append(value_22)
                    try:
                        value_23 = -(1.0)
                        return value_23
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_24 = local_t2p_l6748_0351210bed_9
                return value_24
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_e6acf59f7f = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_e6acf59f7f(state, local_t2p_l6749_b253dce07e_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_e6acf59f7f"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_e6acf59f7f, unit_1b146fe98089, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_e6acf59f7f:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_e6acf59f7f = True
    with state._heap.frame(state, (local_t2p_l6749_b253dce07e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Cell("lang")
                        value_3 = _Cell("title")
                        value_4 = _Cell("dir")
                        value_5 = _Vector([value_2, value_3, value_4], 3)
                        local_t2p_l6750_6bb96d2c2e_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l6750_6bb96d2c2e_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l6751_1a5c157016_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l6749_b253dce07e_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("HTMLElement")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(True)
                _roots.operands[-1].append(value_13)
                value_14 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_11, value_12, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l6752_1051302985_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l6753_6f8e0d3010_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l6753_6f8e0d3010_15
                            value_18 = local_t2p_l6751_1a5c157016_8.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            try:
                                value_25 = local_t2p_l6751_1a5c157016_8.get()
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                value_27 = local_t2p_l6753_6f8e0d3010_15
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
                                local_t2p_l6754_af8fa73282_30 = value_30
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l6752_1051302985_14.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell("HTMLElement.prototype")
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l6754_af8fa73282_30
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell("get")
                                _roots.operands[-1].append(value_38)
                                value_39 = local_t2p_l6749_b253dce07e_0.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _roots.operands[-1].append(value_40)
                                value_41 = local_t2p_l6754_af8fa73282_30
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                def value_43(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_44 = capture0.get()
                                        value_45 = _Cell(value_44)
                                        value_46 = capture1.get()
                                        value_47 = _Cell(value_46)
                                        return value_43(value_45, value_47)
                                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194), (state, capture0, capture1,))
                                value_48 = _roots.keep(value_43(value_40, value_42))
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_34, value_35, value_37, value_38, value_49)
                                _roots.operands[-1].append(value_50)
                            with _roots.heap.statement_context:
                                value_51 = local_t2p_l6752_1051302985_14.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell("HTMLElement.prototype")
                                _roots.operands[-1].append(value_54)
                                value_55 = local_t2p_l6754_af8fa73282_30
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell("set")
                                _roots.operands[-1].append(value_57)
                                value_58 = local_t2p_l6749_b253dce07e_0.get()
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = local_t2p_l6754_af8fa73282_30
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                def value_62(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_63 = capture0.get()
                                        value_64 = _Cell(value_63)
                                        value_65 = capture1.get()
                                        value_66 = _Cell(value_65)
                                        return value_62(value_64, value_66)
                                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12), (state, capture0, capture1,))
                                value_67 = _roots.keep(value_62(value_59, value_61))
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_53, value_54, value_56, value_57, value_68)
                                _roots.operands[-1].append(value_69)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_70 = local_t2p_l6753_6f8e0d3010_15
                                value_71 = value_70 + 1.0
                                local_t2p_l6753_6f8e0d3010_15 = value_71
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_72 = local_t2p_l6749_b253dce07e_0.get()
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = _Cell("Document")
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(True)
                _roots.operands[-1].append(value_75)
                value_76 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_73, value_74, value_75)
                _roots.operands[-1].append(value_76)
                local_t2p_l6755_87a33d382b_76 = _roots.bind(_Cell(value_76))
            with _roots.heap.statement_context:
                value_78 = local_t2p_l6755_87a33d382b_76.get()
                _roots.operands[-1].append(value_78)
                value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = _Cell("Document.prototype")
                _roots.operands[-1].append(value_81)
                value_82 = _Cell("title")
                _roots.operands[-1].append(value_82)
                value_83 = _Cell("get")
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l6749_b253dce07e_0.get()
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                def value_86(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_87 = capture0.get()
                        value_88 = _Cell(value_87)
                        return value_86(value_88)
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1), (state, capture0,))
                value_89 = _roots.keep(value_86(value_85))
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_80, value_81, value_82, value_83, value_90)
                _roots.operands[-1].append(value_91)
            with _roots.heap.statement_context:
                value_92 = local_t2p_l6755_87a33d382b_76.get()
                _roots.operands[-1].append(value_92)
                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                _roots.operands[-1].append(value_93)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = _Cell("Document.prototype")
                _roots.operands[-1].append(value_95)
                value_96 = _Cell("title")
                _roots.operands[-1].append(value_96)
                value_97 = _Cell("set")
                _roots.operands[-1].append(value_97)
                value_98 = local_t2p_l6749_b253dce07e_0.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                def value_100(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_101 = capture0.get()
                        value_102 = _Cell(value_101)
                        return value_100(value_102)
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee), (state, capture0,))
                value_103 = _roots.keep(value_100(value_99))
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_94, value_95, value_96, value_97, value_104)
                _roots.operands[-1].append(value_105)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194(state, local_t2p_l6756_399261f4da_0, local_t2p_l6757_16540a0489_1, local_t2p_l6758_40b1ca6a92_2, local_t2p_l6759_350185bcb7_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194, unit_a3f5c78ce292, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_adef23a194 = True
    with state._heap.frame(state, (local_t2p_l6756_399261f4da_0, local_t2p_l6757_16540a0489_1, local_t2p_l6758_40b1ca6a92_2, local_t2p_l6759_350185bcb7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6756_399261f4da_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l6756_399261f4da_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l6758_40b1ca6a92_2.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_html_attributes_ts_index__13b737155f(state, value_10, value_13)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l6757_16540a0489_1.get()
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_8, value_15, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l6760_c6cb547553_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l6760_c6cb547553_18.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._read_tag_37f69ecb266d05(value_20, _roots.operands[-1])
                value_22 = value_21 == 4
                if value_22:
                    value_24 = local_t2p_l6760_c6cb547553_18.get()
                    _roots.operands[-1].append(value_24)
                    if value_24.tag != 4:
                        raise PortableFault(1, None)
                    value_25 = value_24._read(0)
                    value_23 = value_25
                else:
                    value_23 = ""
                local_t2p_l6761_541eeaee07_25 = value_23
            with _roots.heap.statement_context:
                value_27 = local_t2p_l6757_16540a0489_1.get()
                value_28 = value_27 == "dir"
                if value_28:
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l6761_541eeaee07_25
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_30)
                        local_t2p_l6762_8059187218_31 = value_31
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l6762_8059187218_31
                        value_34 = value_33 == "ltr"
                        value_35 = value_34
                        if not value_34:
                            value_36 = local_t2p_l6762_8059187218_31
                            value_37 = value_36 == "rtl"
                            value_35 = value_37
                        value_38 = value_35
                        if not value_35:
                            value_39 = local_t2p_l6762_8059187218_31
                            value_40 = value_39 == "auto"
                            value_38 = value_40
                        if value_38:
                            value_42 = local_t2p_l6762_8059187218_31
                            value_41 = value_42
                        else:
                            value_41 = ""
                        value_43 = _Cell(value_41)
                        _roots.operands[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_43)
                        _roots.operands[-1].append(value_44)
                        _roots.operands[0].append(value_44)
                        return value_44
                else:
                    pass
            with _roots.heap.statement_context:
                value_45 = local_t2p_l6761_541eeaee07_25
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_46)
                _roots.operands[-1].append(value_47)
                _roots.operands[0].append(value_47)
                return value_47
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12(state, local_t2p_l6763_dcf42ce335_0, local_t2p_l6764_3a1f07900f_1, local_t2p_l6765_aaa1a3e27d_2, local_t2p_l6766_d26d83382d_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12, unit_73e301235121, unit_8bbb157562b1, unit_bc6bfd611a40, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_7264c5bf12 = True
    with state._heap.frame(state, (local_t2p_l6763_dcf42ce335_0, local_t2p_l6764_3a1f07900f_1, local_t2p_l6765_aaa1a3e27d_2, local_t2p_l6766_d26d83382d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6763_dcf42ce335_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l6765_aaa1a3e27d_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_html_attributes_ts_index__13b737155f(state, value_6, value_9)
                local_t2p_l6767_a7a73ef31f_10 = value_10
            with _roots.heap.statement_context:
                value_12 = local_t2p_l6766_d26d83382d_3.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = _roots.keep(len(value_13.cells))
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("t2p: direct HTML attribute setter needs its missing-argument protocol")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l6766_d26d83382d_3.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = _roots.keep(0.0)
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_21.cells):
                    raise PortableFault(1, None)
                value_24 = value_21.cells[value_23].get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l6764_3a1f07900f_1.get()
                value_28 = "Failed to set the '" + value_27
                value_29 = value_28 + "' property on 'HTMLElement': "
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_26, value_30)
                local_t2p_l6768_5df949002c_31 = value_31
            with _roots.heap.statement_context:
                value_33 = local_t2p_l6763_dcf42ce335_0.get()
                _roots.operands[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _roots.operands[-1].append(value_34)
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l6767_a7a73ef31f_10
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l6764_3a1f07900f_1.get()
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l6768_5df949002c_31
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_36, value_38, value_40, value_42)
            with _roots.heap.statement_context:
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1(state, local_t2p_l6769_604e24fbb3_0, local_t2p_l6770_7d66fa8583_1, local_t2p_l6771_e94a55f86d_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1, unit_557cc4ea44b0, unit_a3f5c78ce292, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_26d90acdb1 = True
    with state._heap.frame(state, (local_t2p_l6769_604e24fbb3_0, local_t2p_l6770_7d66fa8583_1, local_t2p_l6771_e94a55f86d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6769_604e24fbb3_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6770_7d66fa8583_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("Document")
                _roots.operands[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_5, value_8, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6769_604e24fbb3_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(0.0)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f(state, value_12, value_13)
                local_t2p_l6772_306abe0742_14 = value_14
            with _roots.heap.statement_context:
                value_16 = local_t2p_l6772_306abe0742_14
                value_17 = value_16 < 0.0
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_18)
                        _roots.operands[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l6769_604e24fbb3_0.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l6772_306abe0742_14
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425(state, value_23, value_25)
                _roots.operands[-1].append(value_26)
                local_t2p_l6773_ccdbe55ef7_26 = _roots.bind(_Cell(value_26))
            with _roots.heap.statement_context:
                value_28 = local_t2p_l6773_ccdbe55ef7_26.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._read_tag_37f69ecb266d05(value_28, _roots.operands[-1])
                value_30 = value_29 == 4
                if value_30:
                    value_32 = local_t2p_l6773_ccdbe55ef7_26.get()
                    _roots.operands[-1].append(value_32)
                    if value_32.tag != 4:
                        raise PortableFault(1, None)
                    value_33 = value_32._read(0)
                    value_34 = _Cell(value_33)
                    _roots.operands[-1].append(value_34)
                    value_35 = fn_t2p_rt_browser_html_attributes_ts_collap_bf00383e5a(state, value_34)
                    value_31 = value_35
                else:
                    value_31 = ""
                value_36 = _Cell(value_31)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee(state, local_t2p_l6774_7ebf8592ae_0, local_t2p_l6775_eb6e064cd6_1, local_t2p_l6776_2b77fe933d_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee, unit_557cc4ea44b0, unit_73e301235121, unit_8bbb157562b1, unit_aae94d9c4648, unit_bc6bfd611a40, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_2a193f78ee = True
    with state._heap.frame(state, (local_t2p_l6774_7ebf8592ae_0, local_t2p_l6775_eb6e064cd6_1, local_t2p_l6776_2b77fe933d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6774_7ebf8592ae_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l6775_eb6e064cd6_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("Document")
                _roots.operands[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_5, value_8, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l6776_2b77fe933d_2.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = _roots.keep(len(value_12.cells))
                value_14 = int(value_13) & ((1 << 64) - 1)
                value_15 = float(value_14)
                value_16 = value_15 == 0.0
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = _Cell("t2p: direct document title setter needs its missing-argument protocol")
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_17)
                        _roots.operands[-1].append(value_18)
                        _roots.operands[0].append(value_18)
                        return value_18
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l6776_2b77fe933d_2.get()
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = _roots.keep(0.0)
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
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("Failed to set the 'title' property on 'Document': ")
                _roots.operands[-1].append(value_26)
                value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_25, value_26)
                local_t2p_l6777_3badb8e59a_27 = value_27
            with _roots.heap.statement_context:
                value_29 = local_t2p_l6774_7ebf8592ae_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(0.0)
                _roots.operands[-1].append(value_31)
                value_32 = fn_t2p_rt_browser_html_attributes_ts_title__0d415c420f(state, value_30, value_31)
                local_t2p_l6778_25e1d81948_32 = value_32
            with _roots.heap.statement_context:
                value_34 = local_t2p_l6778_25e1d81948_32
                value_35 = value_34 < 0.0
                if value_35:
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l6774_7ebf8592ae_0.get()
                        _roots.operands[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = _Cell(0.0)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell("html")
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_39, value_40, value_41)
                        local_t2p_l6779_9fb235af55_42 = value_42
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l6779_9fb235af55_42
                        value_45 = value_44 < 0.0
                        if value_45:
                            value_47 = _roots.keep(-(1.0))
                            value_46 = value_47
                        else:
                            value_48 = local_t2p_l6774_7ebf8592ae_0.get()
                            _roots.operands[-1].append(value_48)
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            _roots.operands[-1].append(value_49)
                            value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = local_t2p_l6779_9fb235af55_42
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell("head")
                            _roots.operands[-1].append(value_54)
                            value_55 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_51, value_53, value_54)
                            value_46 = value_55
                        local_t2p_l6780_64ce5467a3_55 = value_46
                    with _roots.heap.statement_context:
                        value_57 = local_t2p_l6780_64ce5467a3_55
                        value_58 = value_57 < 0.0
                        if value_58:
                            with _roots.heap.statement_context:
                                value_59 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_59)
                                _roots.operands[0].append(value_59)
                                return value_59
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l6774_7ebf8592ae_0.get()
                        _roots.operands[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell("title")
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell("http://www.w3.org/1999/xhtml")
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9(state, value_63, value_64, value_65)
                        local_t2p_l6778_25e1d81948_32 = value_66
                    with _roots.heap.statement_context:
                        value_67 = local_t2p_l6774_7ebf8592ae_0.get()
                        _roots.operands[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = (value_68._fields[0].get() if value_68._addressed & (1 << 0) else value_68._fields[0])
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = local_t2p_l6780_64ce5467a3_55
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = local_t2p_l6778_25e1d81948_32
                        value_74 = _Cell(value_73)
                        _roots.operands[-1].append(value_74)
                        value_75 = _roots.keep(-(1.0))
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b(state, value_70, value_72, value_74, value_76)
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l6774_7ebf8592ae_0.get()
                _roots.operands[-1].append(value_78)
                if value_78 is None:
                    raise PortableFault(1, None)
                value_79 = value_78.get()
                _roots.operands[-1].append(value_79)
                value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = local_t2p_l6778_25e1d81948_32
                value_83 = _Cell(value_82)
                _roots.operands[-1].append(value_83)
                value_84 = local_t2p_l6777_3badb8e59a_27
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138(state, value_81, value_83, value_85)
            with _roots.heap.statement_context:
                value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_87)
                _roots.operands[0].append(value_87)
                return value_87
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
