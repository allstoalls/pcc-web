# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc = False
def fn_t2p_rt_styles_ts_cellExport_566____33fe442efc(state, local_t2p_l30830_e5b121c157_0, local_t2p_l30831_558669db3a_1, local_t2p_l30832_fa2286e26e_2):
    "Generated function: fn_t2p_rt_styles_ts_cellExport_566____33fe442efc"
    global _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc, unit_5f1acd6a945c
    if not _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_rt_styles_ts_cellExport_566____33fe442efc = True
    with state._heap.frame(state, (local_t2p_l30830_e5b121c157_0, local_t2p_l30831_558669db3a_1, local_t2p_l30832_fa2286e26e_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l30831_558669db3a_1.get()
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l30830_e5b121c157_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l30831_558669db3a_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l30832_fa2286e26e_2.get()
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
def fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af(state, local_t2p_l30833_b328f27ba1_0, local_t2p_l30834_61a12552d6_1, local_t2p_l30835_253b526dfa_2, local_t2p_l30836_d4aa0a6249_3, local_t2p_l30837_4b48a50d68_4, local_t2p_l30838_73080fd56f_5, local_t2p_l30839_9be6c3c7b8_6):
    "Generated function: fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af"
    global _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af, unit_5f1acd6a945c, unit_978244ecfe9e, unit_fa6768f26563
    if not _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_styles_ts_jsStylesheetModule_876__bba60164af = True
    with state._heap.frame(state, (local_t2p_l30833_b328f27ba1_0, local_t2p_l30834_61a12552d6_1, local_t2p_l30835_253b526dfa_2, local_t2p_l30836_d4aa0a6249_3, local_t2p_l30837_4b48a50d68_4, local_t2p_l30838_73080fd56f_5, local_t2p_l30839_9be6c3c7b8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l30833_b328f27ba1_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = local_t2p_l30834_61a12552d6_1.get()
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
                    value_20 = local_t2p_l30836_d4aa0a6249_3.get()
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = len(value_21.cells)
                    value_23 = int(value_22) & ((1 << 64) - 1)
                    value_24 = float(value_23)
                    value_25 = local_t2p_l30837_4b48a50d68_4.get()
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
                    value_32 = local_t2p_l30836_d4aa0a6249_3.get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = len(value_33.cells)
                    value_35 = int(value_34) & ((1 << 64) - 1)
                    value_36 = float(value_35)
                    value_37 = local_t2p_l30838_73080fd56f_5.get()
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
                        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_43)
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
                        local_t2p_l30840_11c1bbb239_45 = _roots.bind(_Cell(value_45))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l30840_11c1bbb239_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l30841_286df831c6_50 = value_50
                _roots.scopes[-1].append(local_t2p_l30841_286df831c6_50)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l30842_cedc07ef43_52 = _roots.bind(_Cell(value_52))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = _roots.keep(local_t2p_l30842_cedc07ef43_52)
                    value_55 = value_54
                local_t2p_l30843_b6887ed520_55 = value_55
                _roots.scopes[-1].append(local_t2p_l30843_b6887ed520_55)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l30844_ce64fde1b5_57 = _roots.bind(_Cell(value_57))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = _roots.keep(local_t2p_l30844_ce64fde1b5_57)
                    value_60 = value_59
                local_t2p_l30845_bebbb7c333_60 = value_60
                _roots.scopes[-1].append(local_t2p_l30845_bebbb7c333_60)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l30846_0e8295b380_61 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_63 = local_t2p_l30846_0e8295b380_61
                            value_64 = local_t2p_l30833_b328f27ba1_0.get()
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
                                    value_71 = local_t2p_l30833_b328f27ba1_0.get()
                                    _stmt_stack[-1].append(value_71)
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l30846_0e8295b380_61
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
                                    local_t2p_l30847_2568c9ad13_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l30847_2568c9ad13_79)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_81 = local_t2p_l30843_b6887ed520_55
                                    if value_81 is None:
                                        raise PortableFault(1, None)
                                    value_82 = value_81.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l30847_2568c9ad13_79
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
                                    value_86 = local_t2p_l30845_bebbb7c333_60
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_87 = value_86.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l30841_286df831c6_50
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l30833_b328f27ba1_0.get()
                                    _stmt_stack[-1].append(value_90)
                                    if value_90 is None:
                                        raise PortableFault(1, None)
                                    value_91 = value_90.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l30846_0e8295b380_61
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
                                    value_97 = local_t2p_l30847_2568c9ad13_79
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
                                value_102 = local_t2p_l30846_0e8295b380_61
                                value_103 = value_102 + 1.0
                                local_t2p_l30846_0e8295b380_61 = value_103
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
                local_t2p_l30848_9be49b259c_106 = value_106
                _roots.scopes[-1].append(local_t2p_l30848_9be49b259c_106)
            except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l30835_253b526dfa_2.get()
                value_109 = value_108 != "none"
                if value_109:
                    _stmt_stack.append([])
                    try:
                        value_110 = local_t2p_l30845_bebbb7c333_60
                        if value_110 is None:
                            raise PortableFault(1, None)
                        value_111 = value_110.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l30841_286df831c6_50
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("default")
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l30848_9be49b259c_106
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
                value_120 = local_t2p_l30841_286df831c6_50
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
                value_125 = local_t2p_l30833_b328f27ba1_0.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l30834_61a12552d6_1.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l30835_253b526dfa_2.get()
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l30836_d4aa0a6249_3.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l30837_4b48a50d68_4.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l30838_73080fd56f_5.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l30839_9be6c3c7b8_6.get()
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l30843_b6887ed520_55
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l30848_9be49b259c_106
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
                value_165 = local_t2p_l30841_286df831c6_50
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = local_t2p_l30845_bebbb7c333_60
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
                value_178 = local_t2p_l30841_286df831c6_50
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

def fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea(state, local_t2p_l30849_70e88e7583_0):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_683____6cf8b6b0ea"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l30849_70e88e7583_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l30849_70e88e7583_0, _leaf_result))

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
                        local_t2p_l30850_b6e322d6af_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l30850_b6e322d6af_1)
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
def fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97(state, local_t2p_l30851_53c4dd0264_0, local_t2p_l30852_b7ea518ff9_1, local_t2p_l30853_3f03e08fd0_2, local_t2p_l30854_e211fc8fae_3, local_t2p_l30855_9614798ad7_4, local_t2p_l30856_a8f6ed634c_5, local_t2p_l30857_c7ac0cda60_6, local_t2p_l30858_1631375fc7_7, local_t2p_l30859_879e7c7744_8) -> None:
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97"
    global _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_c5fed1039dd5, unit_fa6768f26563
    if not _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_styles_ts_t2p_static_fn_1590____a37b9e4d97 = True
    with state._heap.frame(state, (local_t2p_l30851_53c4dd0264_0, local_t2p_l30852_b7ea518ff9_1, local_t2p_l30853_3f03e08fd0_2, local_t2p_l30854_e211fc8fae_3, local_t2p_l30855_9614798ad7_4, local_t2p_l30856_a8f6ed634c_5, local_t2p_l30857_c7ac0cda60_6, local_t2p_l30858_1631375fc7_7, local_t2p_l30859_879e7c7744_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l30860_94407b8962_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_11 = local_t2p_l30860_94407b8962_9
                            value_12 = local_t2p_l30851_53c4dd0264_0.get()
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
                                value_19 = local_t2p_l30858_1631375fc7_7.get()
                                _stmt_stack[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l30860_94407b8962_9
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
                                value_26 = local_t2p_l30852_b7ea518ff9_1.get()
                                _stmt_stack[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l30860_94407b8962_9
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
                                value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_32)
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
                                value_36 = local_t2p_l30860_94407b8962_9
                                value_37 = value_36 + 1.0
                                local_t2p_l30860_94407b8962_9 = value_37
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
                value_38 = local_t2p_l30853_3f03e08fd0_2.get()
                value_39 = value_38 == "text"
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l30859_879e7c7744_8.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l30857_c7ac0cda60_6.get()
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_43)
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
                        value_47 = local_t2p_l30853_3f03e08fd0_2.get()
                        value_48 = value_47 == "object"
                        if value_48:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l30861_5e4da30f85_49 = _roots.bind(_Cell(value_49))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l30862_8d6237c217_50 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_52 = local_t2p_l30862_8d6237c217_50
                                                value_53 = local_t2p_l30854_e211fc8fae_3.get()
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
                                                    nonlocal local_t2p_l30862_8d6237c217_50
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_61 = local_t2p_l30855_9614798ad7_4.get()
                                                            _stmt_stack[-1].append(value_61)
                                                            if value_61 is None:
                                                                raise PortableFault(1, None)
                                                            value_62 = value_61.get()
                                                            _stmt_stack[-1].append(value_62)
                                                            value_63 = local_t2p_l30862_8d6237c217_50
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
                                                            value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            local_t2p_l30863_97d54e42dd_68 = value_68
                                                            _roots.scopes[-1].append(local_t2p_l30863_97d54e42dd_68)
                                                        with _roots.heap.statement_context:
                                                            value_70 = local_t2p_l30856_a8f6ed634c_5.get()
                                                            _stmt_stack[-1].append(value_70)
                                                            if value_70 is None:
                                                                raise PortableFault(1, None)
                                                            value_71 = value_70.get()
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = local_t2p_l30862_8d6237c217_50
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
                                                                    value_76 = local_t2p_l30861_5e4da30f85_49.get()
                                                                    _stmt_stack[-1].append(value_76)
                                                                    value_77 = _storage._copy_722c8d56560652(value_76, False)
                                                                    _stmt_stack[-1].append(value_77)
                                                                    value_78 = _Cell(value_77)
                                                                    _stmt_stack[-1].append(value_78)
                                                                    value_79 = local_t2p_l30863_97d54e42dd_68
                                                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                                                    _stmt_stack[-1].append(value_80)
                                                                    value_81 = _Cell(value_80)
                                                                    _stmt_stack[-1].append(value_81)
                                                                    value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsLiteralPrototype_21443__f38fd9ee8b(state, value_78, value_81)
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_83 = local_t2p_l30861_5e4da30f85_49.get()
                                                                    _stmt_stack[-1].append(value_83)
                                                                    value_84 = _storage._copy_722c8d56560652(value_83, False)
                                                                    _stmt_stack[-1].append(value_84)
                                                                    value_85 = _Cell(value_84)
                                                                    _stmt_stack[-1].append(value_85)
                                                                    value_86 = local_t2p_l30854_e211fc8fae_3.get()
                                                                    _stmt_stack[-1].append(value_86)
                                                                    if value_86 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_87 = value_86.get()
                                                                    _stmt_stack[-1].append(value_87)
                                                                    value_88 = local_t2p_l30862_8d6237c217_50
                                                                    value_89 = value_88
                                                                    if math.isnan(value_89):
                                                                        value_89 = 0
                                                                    elif math.isinf(value_89):
                                                                        value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                                    else:
                                                                        value_89 = int(value_89)
                                                                    value_90 = int(value_89) & ((1 << 64) - 1)
                                                                    if value_90 < 0 or value_90 >= len(value_87.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_91 = value_87.cells[value_90].get()
                                                                    value_92 = _Cell(value_91)
                                                                    _stmt_stack[-1].append(value_92)
                                                                    value_93 = local_t2p_l30863_97d54e42dd_68
                                                                    value_94 = _storage._copy_722c8d56560652(value_93, False)
                                                                    _stmt_stack[-1].append(value_94)
                                                                    value_95 = _Cell(value_94)
                                                                    _stmt_stack[-1].append(value_95)
                                                                    value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_85, value_92, value_95)
                                                value_60()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_97():
                                                    nonlocal local_t2p_l30862_8d6237c217_50
                                                    try:
                                                        value_98 = local_t2p_l30862_8d6237c217_50
                                                        value_99 = value_98 + 1.0
                                                        local_t2p_l30862_8d6237c217_50 = value_99
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_97()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                _stmt_stack.append([])
                                try:
                                    value_100 = local_t2p_l30859_879e7c7744_8.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l30861_5e4da30f85_49.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _storage._copy_722c8d56560652(value_102, False)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_104)
                                except (_Return, _Thrown) as _stmt_error:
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
                                value_106 = local_t2p_l30853_3f03e08fd0_2.get()
                                value_107 = value_106 != "none"
                                if value_107:
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = _Cell("t2p: unsupported native stylesheet default")
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_108)
                                        _stmt_stack[-1].append(value_109)
                                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb(state, local_t2p_l30864_0fb0edf2fc_0):
    "Generated function: fn_t2p_rt_styles_ts_t2p_static_fn_2131____3245e479eb"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l30864_0fb0edf2fc_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l30864_0fb0edf2fc_0, _leaf_result))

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
                        local_t2p_l30865_852e0ad0ce_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l30865_852e0ad0ce_1)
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
