# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc = False
def fn_t2p_rt_styles_ts_cellExport_566____33fe442efc(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2):
    "Generated function: fn_t2p_rt_styles_ts_cellExport_566____33fe442efc"
    global _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc, unit_5f1acd6a945c
    if not _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1_135d58562b_1.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1_135d58562b_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2_2f5406a576_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12(capture0):
                    def invoke():
                        return fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea(state, capture0)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_5, value_7, value_9, value_16)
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

_linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af = False
def fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af(state, local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4, local_t2p_l8_73d7c64049_5, local_t2p_l9_48b1474cb7_6):
    "Generated function: fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af"
    global _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af, unit_5f1acd6a945c, unit_ac73ed8aef22, unit_fa6768f26563
    if not _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af = True
    with state._heap.frame(state, (local_t2p_l3_4724bf89c3_0, local_t2p_l4_683efe3e44_1, local_t2p_l5_b0cb50bf84_2, local_t2p_l6_67104717c4_3, local_t2p_l7_cf2c831fd4_4, local_t2p_l8_73d7c64049_5, local_t2p_l9_48b1474cb7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = local_t2p_l4_683efe3e44_1.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = len(value_14.cells)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = float(value_16)
                value_18 = value_12 != value_17
                value_19 = value_18
                if not value_18:
                    value_20 = local_t2p_l6_67104717c4_3.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = local_t2p_l7_cf2c831fd4_4.get()
                    _stmt_stack[-1].append(value_25)
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = len(value_26.cells)
                    value_28 = int(value_27) & ((1 << 64) - 1)
                    value_29 = float(value_28)
                    value_30 = value_24 != value_29
                    value_19 = value_30
                value_31 = value_19
                if not value_19:
                    value_32 = local_t2p_l6_67104717c4_3.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = local_t2p_l8_73d7c64049_5.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37 is None:
                        raise PortableFault(1, None)
                    value_38 = value_37.get()
                    _stmt_stack[-1].append(value_38)
                    value_39 = len(value_38.cells)
                    value_40 = int(value_39) & ((1 << 64) - 1)
                    value_41 = float(value_40)
                    value_42 = value_36 != value_41
                    value_31 = value_42
                if value_31:
                    _stmt_stack.append([])
                    try:
                        value_43 = _Cell("t2p: inconsistent native stylesheet exports")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_43)
                        _stmt_stack[-1].append(value_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_45 = _Vector([], 0)
                        local_t2p_l10_bfb1783f2d_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l10_bfb1783f2d_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l11_3de17e38ad_50 = value_50
                _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_50)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = _Vector([], 0)
                        local_t2p_l12_ce5cecb714_52 = _roots.bind(_Cell(value_52))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l12_ce5cecb714_52)
                    value_55 = value_54
                local_t2p_l13_7c5e0b83ce_55 = value_55
                _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_55)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_57 = _Vector([], 0)
                        local_t2p_l14_1e0578a88a_57 = _roots.bind(_Cell(value_57))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l14_1e0578a88a_57)
                    value_60 = value_59
                local_t2p_l15_c11a0aeb31_60 = value_60
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_60)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l16_0ee134e0ea_61 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_63 = local_t2p_l16_0ee134e0ea_61
                            value_64 = local_t2p_l3_4724bf89c3_0.get()
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            value_66 = len(value_65.cells)
                            value_67 = int(value_66) & ((1 << 64) - 1)
                            value_68 = float(value_67)
                            value_69 = value_63 < value_68
                            value_70 = value_69
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_70:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l3_4724bf89c3_0.get()
                                    _stmt_stack[-1].append(value_71)
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l16_0ee134e0ea_61
                                    value_74 = value_73
                                    if math.isnan(value_74):
                                        value_74 = 0
                                    elif math.isinf(value_74):
                                        value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                    else:
                                        value_74 = int(value_74)
                                    value_75 = int(value_74) & ((1 << 64) - 1)
                                    if value_75 < 0 or value_75 >= len(value_72.cells):
                                        raise PortableFault(1, None)
                                    value_76 = value_72.cells[value_75].get()
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(False)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l17_abcbcd630c_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_79)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_81 = local_t2p_l13_7c5e0b83ce_55
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l17_abcbcd630c_79
                                    value_84 = value_82.capacity
                                    try:
                                        value_82.cells.append(_Cell(value_83))
                                        value_85 = len(value_82.cells)
                                        value_82.capacity = value_84 if value_85 <= value_84 else max(value_85, max(1, value_84 * 2))
                                        if value_82.capacity != value_84:
                                            value_82.owner = object()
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
                                    value_86 = local_t2p_l15_c11a0aeb31_60
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l11_3de17e38ad_50
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l3_4724bf89c3_0.get()
                                    _stmt_stack[-1].append(value_90)
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l16_0ee134e0ea_61
                                    value_93 = value_92
                                    if math.isnan(value_93):
                                        value_93 = 0
                                    elif math.isinf(value_93):
                                        value_93 = ((1 << 64) - 1) if value_93 > 0 else 0
                                    else:
                                        value_93 = int(value_93)
                                    value_94 = int(value_93) & ((1 << 64) - 1)
                                    if value_94 < 0 or value_94 >= len(value_91.cells):
                                        raise PortableFault(1, None)
                                    value_95 = value_91.cells[value_94].get()
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l17_abcbcd630c_79
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = fn_t2p_rt_styles_ts_cellExport_566____33fe442efc(state, value_89, value_96, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = value_87.capacity
                                    try:
                                        value_87.cells.append(_Cell(value_99))
                                        value_101 = len(value_87.cells)
                                        value_87.capacity = value_100 if value_101 <= value_100 else max(value_101, max(1, value_100 * 2))
                                        if value_87.capacity != value_100:
                                            value_87.owner = object()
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
                                value_102 = local_t2p_l16_0ee134e0ea_61
                                value_103 = value_102 + 1.0
                                local_t2p_l16_0ee134e0ea_61 = value_103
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
                value_104 = _Cell("default")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(False)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_104, value_105)
                _stmt_stack[-1].append(value_106)
                local_t2p_l18_8601e4b9fd_106 = value_106
                _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_106)
            except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l5_b0cb50bf84_2.get()
                value_109 = value_108 != "none"
                if value_109:
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l15_c11a0aeb31_60
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l11_3de17e38ad_50
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("default")
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l18_8601e4b9fd_106
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = fn_t2p_rt_styles_ts_cellExport_566____33fe442efc(state, value_113, value_114, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = value_111.capacity
                        try:
                            value_111.cells.append(_Cell(value_117))
                            value_119 = len(value_111.cells)
                            value_111.capacity = value_118 if value_119 <= value_118 else max(value_119, max(1, value_118 * 2))
                            if value_111.capacity != value_118:
                                value_111.owner = object()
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
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l11_3de17e38ad_50
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                def value_122():
                    def invoke():
                        return fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe(state)
                    def clone():
                        return value_122()
                    return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe), (state, ))
                value_123 = _roots.keep(value_122())
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l3_4724bf89c3_0.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l4_683efe3e44_1.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l5_b0cb50bf84_2.get()
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l6_67104717c4_3.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l7_cf2c831fd4_4.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l8_73d7c64049_5.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l9_48b1474cb7_6.get()
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l13_7c5e0b83ce_55
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l18_8601e4b9fd_106
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                def value_143(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8):
                    def invoke():
                        return fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8)
                    def clone():
                        value_144 = capture0.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture1.get()
                        value_147 = _Cell(value_146)
                        value_148 = capture2.get()
                        value_149 = _Cell(value_148)
                        value_150 = capture3.get()
                        value_151 = _Cell(value_150)
                        value_152 = capture4.get()
                        value_153 = _Cell(value_152)
                        value_154 = capture5.get()
                        value_155 = _Cell(value_154)
                        value_156 = capture6.get()
                        value_157 = _Cell(value_156)
                        value_158 = capture7.get()
                        value_159 = _Cell(value_158)
                        value_160 = capture8.get()
                        value_161 = _Cell(value_160)
                        return value_143(value_145, value_147, value_149, value_151, value_153, value_155, value_157, value_159, value_161)
                    return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8,))
                value_162 = _roots.keep(value_143(value_126, value_128, value_130, value_132, value_134, value_136, value_138, value_140, value_142))
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_121, value_124, value_163)
            except (_Return, _Thrown) as _stmt_error:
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
                value_165 = local_t2p_l11_3de17e38ad_50
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = local_t2p_l15_c11a0aeb31_60
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                def value_169(capture0):
                    def invoke():
                        return fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb(state, capture0)
                    def clone():
                        value_170 = capture0.get()
                        value_171 = _Cell(value_170)
                        return value_169(value_171)
                    return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb), (state, capture0,))
                value_172 = _roots.keep(value_169(value_168))
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                def value_174():
                    def invoke():
                        return fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a(state)
                    def clone():
                        return value_174()
                    return _Function(fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a, invoke, clone, state._function_code(fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a), (state, ))
                value_175 = _roots.keep(value_174())
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_166, value_173, value_176)
            except (_Return, _Thrown) as _stmt_error:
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
                value_178 = local_t2p_l11_3de17e38ad_50
                _roots.operands[0].append(value_178)
                return value_178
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

def fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea(state, local_t2p_l19_4c1a73dcb3_0):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l19_4c1a73dcb3_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l19_4c1a73dcb3_0, _leaf_result))

def fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe(state):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_1572____4342df4ebe"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l20_414de710bd_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l20_414de710bd_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97 = False
def fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, local_t2p_l26_3953cfda15_5, local_t2p_l27_bbe1d21ecf_6, local_t2p_l28_fa5f01525c_7, local_t2p_l29_4c5d1997b2_8) -> None:
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97"
    global _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97 = True
    with state._heap.frame(state, (local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, local_t2p_l25_e68f9c066f_4, local_t2p_l26_3953cfda15_5, local_t2p_l27_bbe1d21ecf_6, local_t2p_l28_fa5f01525c_7, local_t2p_l29_4c5d1997b2_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l30_f4b3324412_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l30_f4b3324412_9
                            value_12 = local_t2p_l21_5df930dc86_0.get()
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
                                value_19 = local_t2p_l28_fa5f01525c_7.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l30_f4b3324412_9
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
                                value_26 = local_t2p_l22_ac72df1520_1.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l30_f4b3324412_9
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
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_34)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_36 = local_t2p_l30_f4b3324412_9
                                value_37 = value_36 + 1.0
                                local_t2p_l30_f4b3324412_9 = value_37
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
            with _roots.heap.statement_context:
                value_38 = local_t2p_l23_70c7383ef8_2.get()
                value_39 = value_38 == "text"
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l29_4c5d1997b2_8.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l27_bbe1d21ecf_6.get()
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_47 = local_t2p_l23_70c7383ef8_2.get()
                        value_48 = value_47 == "object"
                        if value_48:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l31_c45a39a612_49 = _roots.bind(_Cell(value_49))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l32_adacdc6612_50 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_52 = local_t2p_l32_adacdc6612_50
                                                value_53 = local_t2p_l24_80c640f929_3.get()
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                value_55 = len(value_54.cells)
                                                value_56 = int(value_55) & ((1 << 64) - 1)
                                                value_57 = float(value_56)
                                                value_58 = value_52 < value_57
                                                value_59 = value_58
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_59:
                                                break
                                            try:
                                                def value_60():
                                                    nonlocal local_t2p_l32_adacdc6612_50
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_61 = local_t2p_l25_e68f9c066f_4.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            if value_61 is None:
                                                                raise PortableFault(1, None)
                                                            value_62 = value_61.get()
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = local_t2p_l32_adacdc6612_50
                                                            value_64 = value_63
                                                            if math.isnan(value_64):
                                                                value_64 = 0
                                                            elif math.isinf(value_64):
                                                                value_64 = ((1 << 64) - 1) if value_64 > 0 else 0
                                                            else:
                                                                value_64 = int(value_64)
                                                            value_65 = int(value_64) & ((1 << 64) - 1)
                                                            if value_65 < 0 or value_65 >= len(value_62.cells):
                                                                raise PortableFault(1, None)
                                                            value_66 = value_62.cells[value_65].get()
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsString_15878____0cbde1f106(state, value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            local_t2p_l33_2273933e52_68 = value_68
                                                            _roots.scopes[-1].append(local_t2p_l33_2273933e52_68)
                                                        with _roots.heap.statement_context:
                                                            value_70 = local_t2p_l26_3953cfda15_5.get()
                                                            _stmt_stack[-1].append(value_70)
                                                            if value_70 is None:
                                                                raise PortableFault(1, None)
                                                            value_71 = value_70.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = local_t2p_l32_adacdc6612_50
                                                            value_73 = value_72
                                                            if math.isnan(value_73):
                                                                value_73 = 0
                                                            elif math.isinf(value_73):
                                                                value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                            else:
                                                                value_73 = int(value_73)
                                                            value_74 = int(value_73) & ((1 << 64) - 1)
                                                            if value_74 < 0 or value_74 >= len(value_71.cells):
                                                                raise PortableFault(1, None)
                                                            value_75 = value_71.cells[value_74].get()
                                                            if value_75:
                                                                with _roots.heap.statement_context:
                                                                    value_76 = local_t2p_l31_c45a39a612_49.get()
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = _Cell(value_76)
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = local_t2p_l33_2273933e52_68
                                                                    value_79 = _Cell(value_78)
                                                                    _stmt_stack[-1].append(value_79)
                                                                    value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLiteralPrototype_21231__c481a8ae13(state, value_77, value_79)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_81 = local_t2p_l31_c45a39a612_49.get()
                                                                    _stmt_stack[-1].append(value_81)
                                                                    value_82 = _Cell(value_81)
                                                                    _stmt_stack[-1].append(value_82)
                                                                    value_83 = local_t2p_l24_80c640f929_3.get()
                                                                    _stmt_stack[-1].append(value_83)
                                                                    if value_83 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_84 = value_83.get()
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = local_t2p_l32_adacdc6612_50
                                                                    value_86 = value_85
                                                                    if math.isnan(value_86):
                                                                        value_86 = 0
                                                                    elif math.isinf(value_86):
                                                                        value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                                                    else:
                                                                        value_86 = int(value_86)
                                                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                                                    if value_87 < 0 or value_87 >= len(value_84.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_88 = value_84.cells[value_87].get()
                                                                    value_89 = _Cell(value_88)
                                                                    _stmt_stack[-1].append(value_89)
                                                                    value_90 = local_t2p_l33_2273933e52_68
                                                                    value_91 = _Cell(value_90)
                                                                    _stmt_stack[-1].append(value_91)
                                                                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_89, value_91)
                                                value_60()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_93():
                                                    nonlocal local_t2p_l32_adacdc6612_50
                                                    try:
                                                        value_94 = local_t2p_l32_adacdc6612_50
                                                        value_95 = value_94 + 1.0
                                                        local_t2p_l32_adacdc6612_50 = value_95
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_93()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l29_4c5d1997b2_8.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l31_c45a39a612_49.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_99)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_101 = local_t2p_l23_70c7383ef8_2.get()
                                value_102 = value_101 != "none"
                                if value_102:
                                    _stmt_stack.append([])
                                    try:
                                        value_103 = _Cell("t2p: unsupported native stylesheet default")
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_103)
                                        _stmt_stack[-1].append(value_104)
                                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb(state, local_t2p_l34_ff37ecc8ca_0):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l34_ff37ecc8ca_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l34_ff37ecc8ca_0, _leaf_result))

def fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a(state):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_2160____c210de078a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l35_b2aa569bbd_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l35_b2aa569bbd_1)
                    value_4 = value_3
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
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
