# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86 = False
def fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1):
    "Generated function: fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86"
    global _linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86, unit_4d89f1d7a209
    if not _linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86 = True
    with state._heap.frame(state, (local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l0_f2d30b3280_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1_135d58562b_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = value_20.clone() if value_20 is not None else None
                        value_22 = _Cell(value_21)
                        return value_19(value_22)
                    return _Function(fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd, invoke, clone, state._function_code(fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd), (state, capture0,))
                value_23 = _roots.keep(value_19(value_18))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_6, value_10, value_14, value_15, value_16, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be = False
def fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, local_t2p_l5_b0cb50bf84_3, local_t2p_l6_67104717c4_4):
    "Generated function: fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be"
    global _linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be, unit_3e8550d7330a, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be = True
    with state._heap.frame(state, (local_t2p_l2_2f5406a576_0, local_t2p_l3_4724bf89c3_1, local_t2p_l4_683efe3e44_2, local_t2p_l5_b0cb50bf84_3, local_t2p_l6_67104717c4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3_4724bf89c3_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_3b4846cf47(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7_cf2c831fd4_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_8)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l8_73d7c64049_9 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l8_73d7c64049_9
                            value_12 = local_t2p_l7_cf2c831fd4_8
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
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l7_cf2c831fd4_8
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = local_t2p_l8_73d7c64049_9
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
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                                value_27 = not (value_26)
                                value_28 = value_27
                                if value_27:
                                    value_29 = local_t2p_l7_cf2c831fd4_8
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l8_73d7c64049_9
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
                                    _stmt_stack[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                    value_37 = local_t2p_l4_683efe3e44_2.get()
                                    value_38 = value_36 == value_37
                                    value_28 = value_38
                                if value_28:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_39 = local_t2p_l7_cf2c831fd4_8
                                            if value_39 is None:
                                                raise PortableFault(1, None)
                                            value_40 = value_39.get()
                                            value_41 = local_t2p_l8_73d7c64049_9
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
                                            local_t2p_l9_48b1474cb7_44 = value_44
                                            _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_44)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_46 = local_t2p_l5_b0cb50bf84_3.get()
                                            value_47 = value_46 == "get"
                                            if value_47:
                                                value_49 = local_t2p_l9_48b1474cb7_44
                                                if value_49 is None:
                                                    raise PortableFault(1, None)
                                                value_50 = value_49.get()
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = (value_50._fields[9].get() if value_50._addressed & (1 << 9) else value_50._fields[9])
                                                _stmt_stack[-1].append(value_51)
                                                value_48 = value_51
                                            else:
                                                value_52 = local_t2p_l5_b0cb50bf84_3.get()
                                                value_53 = value_52 == "set"
                                                if value_53:
                                                    value_55 = local_t2p_l9_48b1474cb7_44
                                                    if value_55 is None:
                                                        raise PortableFault(1, None)
                                                    value_56 = value_55.get()
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = (value_56._fields[10].get() if value_56._addressed & (1 << 10) else value_56._fields[10])
                                                    _stmt_stack[-1].append(value_57)
                                                    value_54 = value_57
                                                else:
                                                    value_58 = local_t2p_l9_48b1474cb7_44
                                                    if value_58 is None:
                                                        raise PortableFault(1, None)
                                                    value_59 = value_58.get()
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = (value_59._fields[8].get() if value_59._addressed & (1 << 8) else value_59._fields[8])
                                                    _stmt_stack[-1].append(value_60)
                                                    value_54 = value_60
                                                value_48 = value_54
                                            local_t2p_l10_bfb1783f2d_60 = value_48
                                            _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_60)
                                        with _roots.heap.statement_context:
                                            value_62 = local_t2p_l10_bfb1783f2d_60
                                            if value_62 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_62.get()
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = (value_63._fields[4].get() if value_63._addressed & (1 << 4) else value_63._fields[4])
                                            value_65 = value_64 < 0.0
                                            if value_65:
                                                def value_66():
                                                    nonlocal local_t2p_l8_73d7c64049_9
                                                    with _roots.heap.statement_context:
                                                        value_67 = _Cell("t2p: original browser callable descriptor missing")
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        _roots.operands[0].append(value_68)
                                                        return (value_68,)
                                                _forwarded = value_66()
                                                if _forwarded is not None:
                                                    return _forwarded[0]
                                            else:
                                                pass
                                        _stmt_stack.append([])
                                        try:
                                            value_69 = local_t2p_l10_bfb1783f2d_60
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = local_t2p_l6_67104717c4_4.get()
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = fn_t2p_rt_browser_members_ts_jsBrowserNativ_c5a1f1de86(state, value_70, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            local_t2p_l11_3de17e38ad_73 = _roots.bind(_Cell(value_73))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_75 = local_t2p_l2_2f5406a576_0.get()
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = value_75.tag
                                            value_77 = value_76 == 7
                                            if value_77:
                                                def value_78():
                                                    nonlocal local_t2p_l8_73d7c64049_9
                                                    with _roots.heap.statement_context:
                                                        try:
                                                            local_t2p_l12_ce5cecb714_78 = 0.0
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_80 = local_t2p_l12_ce5cecb714_78
                                                                    value_81 = local_t2p_l2_2f5406a576_0.get()
                                                                    if value_81.tag != 7:
                                                                        raise PortableFault(1, None)
                                                                    value_82 = value_81._read(0)
                                                                    if value_82 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_83 = value_82.get()
                                                                    value_84 = (value_83._fields[3].get() if value_83._addressed & (1 << 3) else value_83._fields[3])
                                                                    if value_84 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_85 = value_84.get()
                                                                    value_86 = len(value_85.cells)
                                                                    value_87 = int(value_86) & ((1 << 64) - 1)
                                                                    value_88 = float(value_87)
                                                                    value_89 = value_80 < value_88
                                                                    value_90 = value_89
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_90:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_91 = local_t2p_l2_2f5406a576_0.get()
                                                                            if value_91.tag != 7:
                                                                                raise PortableFault(1, None)
                                                                            value_92 = value_91._read(0)
                                                                            if value_92 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_93 = value_92.get()
                                                                            value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                                                                            if value_94 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_95 = value_94.get()
                                                                            value_96 = local_t2p_l12_ce5cecb714_78
                                                                            value_97 = value_96
                                                                            if math.isnan(value_97):
                                                                                value_97 = 0
                                                                            elif math.isinf(value_97):
                                                                                value_97 = ((1 << 64) - 1) if value_97 > 0 else 0
                                                                            else:
                                                                                value_97 = int(value_97)
                                                                            value_98 = int(value_97) & ((1 << 64) - 1)
                                                                            if value_98 < 0 or value_98 >= len(value_95.cells):
                                                                                raise PortableFault(1, None)
                                                                            value_99 = value_95.cells[value_98].get()
                                                                            local_t2p_l13_7c5e0b83ce_99 = _roots.bind(_Cell(value_99))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_101 = local_t2p_l13_7c5e0b83ce_99.get()
                                                                            _stmt_stack[-1].append(value_101)
                                                                            if value_101 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_102 = value_101.get()
                                                                            _stmt_stack[-1].append(value_102)
                                                                            value_103 = (value_102._fields[0].get() if value_102._addressed & (1 << 0) else value_102._fields[0])
                                                                            _stmt_stack[-1].append(value_103)
                                                                            value_104 = value_103.tag
                                                                            value_105 = value_104 == 4
                                                                            value_106 = value_105
                                                                            if value_105:
                                                                                value_107 = local_t2p_l13_7c5e0b83ce_99.get()
                                                                                _stmt_stack[-1].append(value_107)
                                                                                if value_107 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_108 = value_107.get()
                                                                                _stmt_stack[-1].append(value_108)
                                                                                value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                                                                                _stmt_stack[-1].append(value_109)
                                                                                if value_109.tag != 4:
                                                                                    raise PortableFault(1, None)
                                                                                value_110 = value_109._read(0)
                                                                                value_111 = local_t2p_l4_683efe3e44_2.get()
                                                                                value_112 = value_110 == value_111
                                                                                value_106 = value_112
                                                                            if value_106:
                                                                                with _roots.heap.statement_context:
                                                                                    value_113 = local_t2p_l5_b0cb50bf84_3.get()
                                                                                    value_114 = value_113 == "get"
                                                                                    if value_114:
                                                                                        try:
                                                                                            value_115 = None
                                                                                            try:
                                                                                                value_117 = local_t2p_l13_7c5e0b83ce_99.get()
                                                                                                if value_117 is None:
                                                                                                    raise PortableFault(1, None)
                                                                                                value_118 = value_117.get()
                                                                                                value_116 = value_118
                                                                                            except PortableFault as value_119:
                                                                                                value_115 = value_119
                                                                                                value_116 = None
                                                                                            value_120 = local_t2p_l11_3de17e38ad_73.get()
                                                                                            if value_115 is not None:
                                                                                                raise value_115
                                                                                            value_116._cell(2).value = value_120
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                    else:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_121 = local_t2p_l5_b0cb50bf84_3.get()
                                                                                            value_122 = value_121 == "set"
                                                                                            if value_122:
                                                                                                def value_123():
                                                                                                    nonlocal local_t2p_l12_ce5cecb714_78, local_t2p_l8_73d7c64049_9
                                                                                                    try:
                                                                                                        value_124 = None
                                                                                                        try:
                                                                                                            value_126 = local_t2p_l13_7c5e0b83ce_99.get()
                                                                                                            if value_126 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_127 = value_126.get()
                                                                                                            value_125 = value_127
                                                                                                        except PortableFault as value_128:
                                                                                                            value_124 = value_128
                                                                                                            value_125 = None
                                                                                                        value_129 = local_t2p_l11_3de17e38ad_73.get()
                                                                                                        if value_124 is not None:
                                                                                                            raise value_124
                                                                                                        value_125._cell(3).value = value_129
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_123()
                                                                                            else:
                                                                                                def value_130():
                                                                                                    nonlocal local_t2p_l12_ce5cecb714_78, local_t2p_l8_73d7c64049_9
                                                                                                    try:
                                                                                                        value_131 = None
                                                                                                        try:
                                                                                                            value_133 = local_t2p_l13_7c5e0b83ce_99.get()
                                                                                                            if value_133 is None:
                                                                                                                raise PortableFault(1, None)
                                                                                                            value_134 = value_133.get()
                                                                                                            value_132 = value_134
                                                                                                        except PortableFault as value_135:
                                                                                                            value_131 = value_135
                                                                                                            value_132 = None
                                                                                                        value_136 = local_t2p_l11_3de17e38ad_73.get()
                                                                                                        if value_131 is not None:
                                                                                                            raise value_131
                                                                                                        value_132._cell(1).value = value_136
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                value_130()
                                                                                try:
                                                                                    value_137 = None
                                                                                    try:
                                                                                        value_139 = local_t2p_l13_7c5e0b83ce_99.get()
                                                                                        if value_139 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_140 = value_139.get()
                                                                                        value_138 = value_140
                                                                                    except PortableFault as value_141:
                                                                                        value_137 = value_141
                                                                                        value_138 = None
                                                                                    if value_137 is not None:
                                                                                        raise value_137
                                                                                    value_138._cell(8).value = ""
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_142 = local_t2p_l11_3de17e38ad_73.get()
                                                                                    _stmt_stack[-1].append(value_142)
                                                                                    raise _Return(value_142)
                                                                            else:
                                                                                pass
                                                                except _Continue:
                                                                    pass
                                                                except _Break:
                                                                    break
                                                                try:
                                                                    try:
                                                                        value_143 = local_t2p_l12_ce5cecb714_78
                                                                        value_144 = value_143 + 1.0
                                                                        local_t2p_l12_ce5cecb714_78 = value_144
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                except _Continue:
                                                                    continue
                                                                except _Break:
                                                                    break
                                                value_78()
                                            else:
                                                pass
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_145 = local_t2p_l8_73d7c64049_9
                                value_146 = value_145 + 1.0
                                local_t2p_l8_73d7c64049_9 = value_146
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
                value_147 = local_t2p_l3_4724bf89c3_1.get()
                value_148 = "t2p: browser member requires its original descriptor: " + value_147
                value_149 = value_148 + "."
                value_150 = local_t2p_l4_683efe3e44_2.get()
                value_151 = value_149 + value_150
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_152)
                _stmt_stack[-1].append(value_153)
                _roots.operands[0].append(value_153)
                return value_153
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4):
    "Generated function: fn_t2p_rt_browser_members_ts_t2p_static_fn__e0102d7bbd"
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l14_1e0578a88a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l18_8601e4b9fd_4.get()
                _stmt_stack[-1].append(value_8)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_9 = value_6.invoke(value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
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
