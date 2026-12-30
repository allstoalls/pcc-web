# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1 = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1(state, local_t2p_l117_eddef7ff3e_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1, unit_1b146fe98089, unit_232313f05355, unit_3fe2d36104ed, unit_466760dbac82, unit_4d89f1d7a209, unit_557cc4ea44b0, unit_a3d24487e414, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b4af222421c8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1 = True
    with state._heap.frame(state, (local_t2p_l117_eddef7ff3e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l117_eddef7ff3e_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                local_t2p_l118_0f6ac37989_4 = value_4
                _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_4)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l117_eddef7ff3e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("Storage")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__3cc95699f3(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l119_ee62bc8e3f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l118_0f6ac37989_4
                value_13 = value_12.tag
                value_14 = value_13 != 7
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("t2p: storage requires a Window")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_15)
                        _stmt_stack[-1].append(value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_17 = _Vector([], 0)
                        local_t2p_l120_83e9545801_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l120_83e9545801_17)
                    value_20 = value_19
                local_t2p_l121_e79894b9e9_20 = value_20
                _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_20)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l122_6062ad4e09_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l122_6062ad4e09_21
                            value_24 = local_t2p_l118_0f6ac37989_4
                            if value_24.tag != 7:
                                raise PortableFault(1, None)
                            value_25 = value_24._read(0)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                            if value_27 is None:
                                raise PortableFault(1, None)
                            value_28 = value_27.get()
                            value_29 = len(value_28.cells)
                            value_30 = int(value_29) & ((1 << 64) - 1)
                            value_31 = float(value_30)
                            value_32 = value_23 < value_31
                            value_33 = value_32
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_33:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_34 = local_t2p_l118_0f6ac37989_4
                                    if value_34.tag != 7:
                                        raise PortableFault(1, None)
                                    value_35 = value_34._read(0)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_39 = local_t2p_l122_6062ad4e09_21
                                    value_40 = value_39
                                    if math.isnan(value_40):
                                        value_40 = 0
                                    elif math.isinf(value_40):
                                        value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                    else:
                                        value_40 = int(value_40)
                                    value_41 = int(value_40) & ((1 << 64) - 1)
                                    if value_41 < 0 or value_41 >= len(value_38.cells):
                                        raise PortableFault(1, None)
                                    value_42 = value_38.cells[value_41].get()
                                    local_t2p_l123_b768544202_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l123_b768544202_42)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l123_b768544202_42
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = (value_45._fields[0].get() if value_45._addressed & (1 << 0) else value_45._fields[0])
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = value_46.tag
                                    value_48 = value_47 != 4
                                    value_49 = value_48
                                    if not value_48:
                                        value_50 = local_t2p_l123_b768544202_42
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                                        _stmt_stack[-1].append(value_52)
                                        if value_52.tag != 4:
                                            raise PortableFault(1, None)
                                        value_53 = value_52._read(0)
                                        value_54 = value_53 != "localStorage"
                                        value_55 = value_54
                                        if value_54:
                                            value_56 = local_t2p_l123_b768544202_42
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                            _stmt_stack[-1].append(value_58)
                                            if value_58.tag != 4:
                                                raise PortableFault(1, None)
                                            value_59 = value_58._read(0)
                                            value_60 = value_59 != "sessionStorage"
                                            value_55 = value_60
                                        value_49 = value_55
                                    if value_49:
                                        def value_61():
                                            nonlocal local_t2p_l122_6062ad4e09_21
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
                                        value_61()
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
                                    value_62 = local_t2p_l123_b768544202_42
                                    if value_62 is None:
                                        raise PortableFault(1, None)
                                    value_63 = value_62.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = (value_63._fields[4].get() if value_63._addressed & (1 << 4) else value_63._fields[4])
                                    value_65 = not (value_64)
                                    value_66 = value_65
                                    if not value_65:
                                        value_67 = local_t2p_l123_b768544202_42
                                        if value_67 is None:
                                            raise PortableFault(1, None)
                                        value_68 = value_67.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = (value_68._fields[8].get() if value_68._addressed & (1 << 8) else value_68._fields[8])
                                        value_70 = value_69 == ""
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l122_6062ad4e09_21
                                            _stmt_stack.append([])
                                            try:
                                                value_72 = _Cell("t2p: expected an unbound storage descriptor")
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_72)
                                                _stmt_stack[-1].append(value_73)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_71()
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
                                    value_74 = local_t2p_l123_b768544202_42
                                    if value_74 is None:
                                        raise PortableFault(1, None)
                                    value_75 = value_74.get()
                                    value_76 = (value_75._fields[0].get() if value_75._addressed & (1 << 0) else value_75._fields[0])
                                    if value_76.tag != 4:
                                        raise PortableFault(1, None)
                                    value_77 = value_76._read(0)
                                    local_t2p_l124_90f030d837_77 = value_77
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l119_ee62bc8e3f_10
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_80, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l125_dfc203f750_85 = _roots.bind(_Cell(value_85))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_87 = local_t2p_l125_dfc203f750_85.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = value_87.tag
                                    value_89 = value_88 == 7
                                    if value_89:
                                        def value_90():
                                            nonlocal local_t2p_l122_6062ad4e09_21, local_t2p_l124_90f030d837_77
                                            try:
                                                value_91 = None
                                                try:
                                                    value_93 = local_t2p_l125_dfc203f750_85.get()
                                                    if value_93.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_94 = value_93._read(0)
                                                    if value_94 is None:
                                                        raise PortableFault(1, None)
                                                    value_95 = value_94.get()
                                                    value_92 = value_95
                                                except PortableFault as value_96:
                                                    value_91 = value_96
                                                    value_92 = None
                                                if value_91 is not None:
                                                    raise value_91
                                                value_92._cell(9).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_90()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_97 = local_t2p_l121_e79894b9e9_20
                                    if value_97 is None:
                                        raise PortableFault(1, None)
                                    value_98 = value_97.get()
                                    _stmt_stack[-1].append(value_98)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l125_dfc203f750_85.get()
                                            _stmt_stack[-1].append(value_99)
                                            def value_100():
                                                nonlocal local_t2p_l122_6062ad4e09_21, local_t2p_l124_90f030d837_77
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_101 = _Vector([], 0)
                                                        local_t2p_l126_a538c967b7_101 = _roots.bind(_Cell(value_101))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_103 = _roots.keep(local_t2p_l126_a538c967b7_101)
                                                    value_104 = value_103
                                                return value_104
                                            value_105 = _roots.keep(value_100())
                                            def value_106():
                                                nonlocal local_t2p_l122_6062ad4e09_21, local_t2p_l124_90f030d837_77
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_107 = _Vector([], 0)
                                                        local_t2p_l127_ca7e0756c7_107 = _roots.bind(_Cell(value_107))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_109 = _roots.keep(local_t2p_l127_ca7e0756c7_107)
                                                    value_110 = value_109
                                                return value_110
                                            value_111 = _roots.keep(value_106())
                                            value_112 = _roots.keep(unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_Storag_e2ce7deb98(value_99, value_105, value_111))
                                            local_t2p_l128_3a025aedb1_112 = _roots.bind(_Cell(value_112))
                                        value_114 = _roots.keep(local_t2p_l128_3a025aedb1_112)
                                        value_115 = value_114
                                    value_116 = value_98.capacity
                                    try:
                                        value_98.cells.append(_Cell(value_115))
                                        value_117 = len(value_98.cells)
                                        value_98.capacity = value_116 if value_117 <= value_116 else max(value_117, max(1, value_116 * 2))
                                        if value_98.capacity != value_116:
                                            value_98.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                _stmt_stack.append([])
                                try:
                                    value_118 = None
                                    try:
                                        value_120 = local_t2p_l123_b768544202_42
                                        if value_120 is None:
                                            raise PortableFault(1, None)
                                        value_121 = value_120.get()
                                        _stmt_stack[-1].append(value_121)
                                        value_119 = value_121
                                    except PortableFault as value_122:
                                        value_118 = value_122
                                        value_119 = None
                                    value_123 = local_t2p_l124_90f030d837_77
                                    value_124 = "get " + value_123
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l124_90f030d837_77
                                    value_128 = "function get " + value_127
                                    value_129 = value_128 + "() { [native code] }"
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(False)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(True)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = local_t2p_l118_0f6ac37989_4
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l125_dfc203f750_85.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    def value_137(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_138 = capture0.get()
                                            value_139 = _storage._copy_e18b50ad06c684(value_138, True)
                                            value_140 = _Cell(value_139)
                                            value_141 = capture1.get()
                                            value_142 = _storage._copy_e18b50ad06c684(value_141, True)
                                            value_143 = _Cell(value_142)
                                            return value_137(value_140, value_143)
                                        return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a), (state, capture0, capture1,))
                                    value_144 = _roots.keep(value_137(value_134, value_136))
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_125, value_126, value_130, value_131, value_132, value_145)
                                    _stmt_stack[-1].append(value_146)
                                    if value_118 is not None:
                                        raise value_118
                                    value_119._cell(2).value = value_146
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_147 = None
                                    try:
                                        value_149 = local_t2p_l123_b768544202_42
                                        if value_149 is None:
                                            raise PortableFault(1, None)
                                        value_150 = value_149.get()
                                        value_148 = value_150
                                    except PortableFault as value_151:
                                        value_147 = value_151
                                        value_148 = None
                                    if value_147 is not None:
                                        raise value_147
                                    value_148._cell(8).value = ""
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
                            try:
                                value_152 = local_t2p_l122_6062ad4e09_21
                                value_153 = value_152 + 1.0
                                local_t2p_l122_6062ad4e09_21 = value_153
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
                value_154 = local_t2p_l121_e79894b9e9_20
                if value_154 is None:
                    raise PortableFault(1, None)
                value_155 = value_154.get()
                _stmt_stack[-1].append(value_155)
                value_156 = len(value_155.cells)
                value_157 = int(value_156) & ((1 << 64) - 1)
                value_158 = float(value_157)
                value_159 = value_158 != 2.0
                if value_159:
                    _stmt_stack.append([])
                    try:
                        value_160 = _Cell("t2p: missing original storage areas")
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_160)
                        _stmt_stack[-1].append(value_161)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_162 = local_t2p_l121_e79894b9e9_20
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                def value_164(capture0):
                    def invoke(argument1):
                        return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d(state, capture0, _Cell(argument1))
                    def clone():
                        value_165 = capture0.get()
                        value_166 = _Cell(value_165)
                        return value_164(value_166)
                    return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d), (state, capture0,))
                value_167 = _roots.keep(value_164(value_163))
                local_t2p_l129_56603719a4_167 = value_167
                _roots.scopes[-1].append(local_t2p_l129_56603719a4_167)
            except (_Return, _Thrown) as _stmt_error:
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
                value_169 = local_t2p_l119_ee62bc8e3f_10
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell("Storage.prototype")
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("length")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("get")
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l129_56603719a4_167
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                def value_176(capture0):
                    def invoke(argument1, argument2):
                        return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_177 = capture0.get()
                        value_178 = value_177.clone() if value_177 is not None else None
                        value_179 = _Cell(value_178)
                        return value_176(value_179)
                    return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932), (state, capture0,))
                value_180 = _roots.keep(value_176(value_175))
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_170, value_171, value_172, value_173, value_181)
                _stmt_stack[-1].append(value_182)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_183 = [_Cell(item) for item in ("getItem", "setItem", "removeItem", "clear", "key",)]
                        value_184 = _Vector(value_183, 5)
                        local_t2p_l130_57da4bd172_184 = _roots.bind(_Cell(value_184))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_186 = _roots.keep(local_t2p_l130_57da4bd172_184)
                    value_187 = value_186
                local_t2p_l131_8161343142_187 = value_187
                _roots.scopes[-1].append(local_t2p_l131_8161343142_187)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l132_5f21fb8a24_188 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_190 = local_t2p_l132_5f21fb8a24_188
                            value_191 = local_t2p_l131_8161343142_187
                            if value_191 is None:
                                raise PortableFault(1, None)
                            value_192 = value_191.get()
                            value_193 = len(value_192.cells)
                            value_194 = int(value_193) & ((1 << 64) - 1)
                            value_195 = float(value_194)
                            value_196 = value_190 < value_195
                            value_197 = value_196
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_197:
                            break
                        try:
                            try:
                                value_198 = local_t2p_l131_8161343142_187
                                if value_198 is None:
                                    raise PortableFault(1, None)
                                value_199 = value_198.get()
                                value_200 = local_t2p_l132_5f21fb8a24_188
                                value_201 = value_200
                                if math.isnan(value_201):
                                    value_201 = 0
                                elif math.isinf(value_201):
                                    value_201 = ((1 << 64) - 1) if value_201 > 0 else 0
                                else:
                                    value_201 = int(value_201)
                                value_202 = int(value_201) & ((1 << 64) - 1)
                                if value_202 < 0 or value_202 >= len(value_199.cells):
                                    raise PortableFault(1, None)
                                value_203 = value_199.cells[value_202].get()
                                local_t2p_l133_93c8fd8dd5_203 = value_203
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_205 = local_t2p_l119_ee62bc8e3f_10
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = _Cell("Storage.prototype")
                                _stmt_stack[-1].append(value_207)
                                value_208 = local_t2p_l133_93c8fd8dd5_203
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell("value")
                                _stmt_stack[-1].append(value_210)
                                value_211 = local_t2p_l129_56603719a4_167
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l133_93c8fd8dd5_203
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                def value_215(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_216 = capture0.get()
                                        value_217 = value_216.clone() if value_216 is not None else None
                                        value_218 = _Cell(value_217)
                                        value_219 = capture1.get()
                                        value_220 = _Cell(value_219)
                                        return value_215(value_218, value_220)
                                    return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3), (state, capture0, capture1,))
                                value_221 = _roots.keep(value_215(value_212, value_214))
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_206, value_207, value_209, value_210, value_222)
                                _stmt_stack[-1].append(value_223)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_224 = local_t2p_l132_5f21fb8a24_188
                                value_225 = value_224 + 1.0
                                local_t2p_l132_5f21fb8a24_188 = value_225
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c234f01b7e3f
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l173_06567c6827_2.get()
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
                value_8 = local_t2p_l173_06567c6827_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 4:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, value_10)
                local_t2p_l174_40543aba3e_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l174_40543aba3e_11
                value_14 = value_13 == ""
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                        _stmt_stack[-1].append(value_15)
                        _roots.operands[0].append(value_15)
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
                value_16 = local_t2p_l171_a234491217_0.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l172_329f1406cf_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l174_40543aba3e_11
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_19, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l175_9a4619eb6b_24 = value_24
                _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l175_9a4619eb6b_24
                value_27 = value_26.tag
                value_28 = value_27 == 1
                if value_28:
                    value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_30)
                    value_29 = value_30
                else:
                    value_31 = local_t2p_l175_9a4619eb6b_24
                    value_29 = value_31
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf(state, local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf = True
    with state._heap.frame(state, (local_t2p_l235_26c22d455c_0, local_t2p_l236_fe30b3e5b5_1, local_t2p_l237_c486ecb3d7_2, local_t2p_l238_82cc8a8f4f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l239_4a1fc9c484_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l239_4a1fc9c484_5)
                    value_8 = value_7
                local_t2p_l240_b2de68daa3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l236_fe30b3e5b5_1.get()
                value_11 = value_10 < 0.0
                if value_11:
                    value_13 = local_t2p_l237_c486ecb3d7_2.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l235_26c22d455c_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l236_fe30b3e5b5_1.get()
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_17, value_19)
                    _stmt_stack[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                    _stmt_stack[-1].append(value_22)
                    value_12 = value_22
                local_t2p_l241_ea025e53d8_22 = value_12
                _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_22)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l242_b6edf2537f_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l242_b6edf2537f_23
                            value_26 = local_t2p_l241_ea025e53d8_22
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = len(value_27.cells)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            value_30 = float(value_29)
                            value_31 = value_25 < value_30
                            value_32 = value_31
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_32:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l240_b2de68daa3_8
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = local_t2p_l242_b6edf2537f_23
                                        local_t2p_l243_ca8ea9adc4_35 = value_35
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = local_t2p_l243_ca8ea9adc4_35
                                    value_38 = value_37 == 0.0
                                    if value_38:
                                        value_39 = "0"
                                    else:
                                        value_40 = local_t2p_l243_ca8ea9adc4_35
                                        value_41 = _roots.keep(_t2p_float_text(value_40, 64, "Decimal"))
                                        value_39 = value_41
                                    value_42 = _roots.keep(value_39)
                                value_43 = "" + value_42
                                value_44 = value_34.capacity
                                try:
                                    value_34.cells.append(_Cell(value_43))
                                    value_45 = len(value_34.cells)
                                    value_34.capacity = value_44 if value_45 <= value_44 else max(value_45, max(1, value_44 * 2))
                                    if value_34.capacity != value_44:
                                        value_34.owner = object()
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
                                value_46 = local_t2p_l242_b6edf2537f_23
                                value_47 = value_46 + 1.0
                                local_t2p_l242_b6edf2537f_23 = value_47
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
                value_48 = local_t2p_l240_b2de68daa3_8
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488(state, local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, local_t2p_l282_eccd916f33_4):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488, unit_978244ecfe9e, unit_97cda5313dde, unit_c6954235e807
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488 = True
    with state._heap.frame(state, (local_t2p_l278_ed361bf816_0, local_t2p_l279_6d31a1df08_1, local_t2p_l280_ccb2842d97_2, local_t2p_l281_864fd093f5_3, local_t2p_l282_eccd916f33_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l278_ed361bf816_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l281_864fd093f5_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_7, value_9)
                local_t2p_l283_a60f7df81f_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_12 = local_t2p_l279_6d31a1df08_1.get()
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        value_14 = len(value_13.cells)
                        value_15 = int(value_14) & ((1 << 64) - 1)
                        value_16 = float(value_15)
                        value_17 = local_t2p_l283_a60f7df81f_10
                        value_18 = value_16 <= value_17
                        value_19 = value_18
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_19:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l279_6d31a1df08_1.get()
                            _stmt_stack[-1].append(value_20)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_22)
                            value_23 = value_21.capacity
                            try:
                                value_21.cells.append(_Cell(value_22))
                                value_24 = len(value_21.cells)
                                value_21.capacity = value_23 if value_24 <= value_23 else max(value_24, max(1, value_23 * 2))
                                if value_21.capacity != value_23:
                                    value_21.owner = object()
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
                value_25 = local_t2p_l279_6d31a1df08_1.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l283_a60f7df81f_10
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
                _stmt_stack[-1].append(value_30)
                value_31 = value_30.tag
                value_32 = value_31 == 0
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_33 = None
                        try:
                            value_35 = local_t2p_l279_6d31a1df08_1.get()
                            _stmt_stack[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _stmt_stack[-1].append(value_36)
                            value_34 = value_36
                        except PortableFault as value_37:
                            value_33 = value_37
                            value_34 = None
                        value_38 = local_t2p_l283_a60f7df81f_10
                        value_39 = value_38
                        if math.isnan(value_39):
                            value_39 = 0
                        elif math.isinf(value_39):
                            value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                        else:
                            value_39 = int(value_39)
                        value_40 = int(value_39) & ((1 << 64) - 1)
                        value_41 = local_t2p_l278_ed361bf816_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l283_a60f7df81f_10
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l280_ccb2842d97_2.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644(state, value_42, value_44, value_46)
                        _stmt_stack[-1].append(value_47)
                        if value_33 is not None:
                            raise value_33
                        if value_40 < 0 or value_40 >= len(value_34.cells):
                            raise PortableFault(1, None)
                        value_34.cells[value_40].value = value_47
                    except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l279_6d31a1df08_1.get()
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                value_50 = local_t2p_l283_a60f7df81f_10
                value_51 = value_50
                if math.isnan(value_51):
                    value_51 = 0
                elif math.isinf(value_51):
                    value_51 = ((1 << 64) - 1) if value_51 > 0 else 0
                else:
                    value_51 = int(value_51)
                value_52 = int(value_51) & ((1 << 64) - 1)
                if value_52 < 0 or value_52 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_53 = value_49.cells[value_52].get()
                _roots.operands[0].append(value_53)
                return value_53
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15(state, local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, local_t2p_l333_c4a0bbdee7_2, local_t2p_l334_b526001ead_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15, unit_978244ecfe9e, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15 = True
    with state._heap.frame(state, (local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, local_t2p_l333_c4a0bbdee7_2, local_t2p_l334_b526001ead_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l334_b526001ead_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 4
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
                value_9 = local_t2p_l334_b526001ead_3.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 4:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_arrayIndex_51044____e22b0f05e0(state, value_11)
                local_t2p_l335_a902c26e78_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l335_a902c26e78_12
                value_15 = value_14 >= 0.0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l335_a902c26e78_12
                        value_17 = local_t2p_l333_c4a0bbdee7_2.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                        _stmt_stack[-1].append(value_19)
                        if value_19 is None:
                            raise PortableFault(1, None)
                        value_20 = value_19.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = (value_20._fields[8].get() if value_20._addressed & (1 << 8) else value_20._fields[8])
                        _stmt_stack[-1].append(value_21)
                        if value_21 is None:
                            raise PortableFault(1, None)
                        value_22 = value_21.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = len(value_22.cells)
                        value_24 = int(value_23) & ((1 << 64) - 1)
                        value_25 = float(value_24)
                        value_26 = value_16 < value_25
                        if value_26:
                            value_28 = local_t2p_l331_04a0b96ad3_0.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l333_c4a0bbdee7_2.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l335_a902c26e78_12
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_31 = value_28.invoke(value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_27 = value_31
                        else:
                            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                            _stmt_stack[-1].append(value_32)
                            value_27 = value_32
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
                value_33 = local_t2p_l334_b526001ead_3.get()
                _stmt_stack[-1].append(value_33)
                if value_33.tag != 4:
                    raise PortableFault(1, None)
                value_34 = value_33._read(0)
                value_35 = value_34 == "length"
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l334_b526001ead_3.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37.tag != 4:
                        raise PortableFault(1, None)
                    value_38 = value_37._read(0)
                    value_39 = value_38 == "item"
                    value_36 = value_39
                value_40 = value_36
                if not value_36:
                    value_41 = local_t2p_l334_b526001ead_3.get()
                    _stmt_stack[-1].append(value_41)
                    if value_41.tag != 4:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    value_43 = value_42 == "getNamedItem"
                    value_40 = value_43
                value_44 = value_40
                if not value_40:
                    value_45 = local_t2p_l334_b526001ead_3.get()
                    _stmt_stack[-1].append(value_45)
                    if value_45.tag != 4:
                        raise PortableFault(1, None)
                    value_46 = value_45._read(0)
                    value_47 = value_46 == "constructor"
                    value_44 = value_47
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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
                value_49 = local_t2p_l332_2e8e5cea2c_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l333_c4a0bbdee7_2.get()
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l334_b526001ead_3.get()
                _stmt_stack[-1].append(value_51)
                if value_51.tag != 4:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_53 = value_49.invoke(value_50, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l336_38fbb941ca_53 = value_53
                _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_53)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l336_38fbb941ca_53
                value_56 = value_55.tag
                value_57 = value_56 == 1
                if value_57:
                    value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_59)
                    value_58 = value_59
                else:
                    value_60 = local_t2p_l336_38fbb941ca_53
                    value_58 = value_60
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff(state, local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff, unit_232313f05355, unit_51fda80c043a
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff = True
    with state._heap.frame(state, (local_t2p_l370_2b87c65c33_0, local_t2p_l371_6ecd3c440e_1, local_t2p_l372_e9c71ca793_2, local_t2p_l373_fd1ef3ff75_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l370_2b87c65c33_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l372_e9c71ca793_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l374_9ec5c4477e_7 = value_7
                _roots.scopes[-1].append(local_t2p_l374_9ec5c4477e_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = len(value_10.cells)
                value_12 = int(value_11) & ((1 << 64) - 1)
                value_13 = float(value_12)
                value_14 = value_13 == 0.0
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = _Cell("Failed to execute 'item' on 'NamedNodeMap': 1 argument required, but only 0 present.")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        _roots.operands[0].append(value_16)
                        return value_16
                    except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l371_6ecd3c440e_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l374_9ec5c4477e_7
                value_19 = local_t2p_l373_fd1ef3ff75_3.get()
                _stmt_stack[-1].append(value_19)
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
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToUint32_164739____05dca5ad25(state, value_24)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_26 = value_17.invoke(value_18, value_25)
                _stmt_stack[-1].append(value_26)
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a(state, local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1, local_t2p_l394_ee865972b1_2, local_t2p_l395_a63f6b0a08_3, local_t2p_l396_9ca710b6bd_4, local_t2p_l397_42544d1d8d_5):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a, unit_232313f05355, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a = True
    with state._heap.frame(state, (local_t2p_l392_0156687b58_0, local_t2p_l393_684f42a4bb_1, local_t2p_l394_ee865972b1_2, local_t2p_l395_a63f6b0a08_3, local_t2p_l396_9ca710b6bd_4, local_t2p_l397_42544d1d8d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l396_9ca710b6bd_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = value_7.tag
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l396_9ca710b6bd_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l396_9ca710b6bd_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = local_t2p_l392_0156687b58_0.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_16, value_18)
                    value_20 = not (value_19)
                    value_14 = value_20
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        _roots.operands[0].append(value_22)
                        return value_22
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l393_684f42a4bb_1.get()
                _roots.operands[0].append(value_23)
                return value_23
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c(state, local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c = True
    with state._heap.frame(state, (local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l420_2323411c5e_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l420_2323411c5e_3)
                    value_6 = value_5
                local_t2p_l421_8683cd7679_6 = value_6
                _roots.scopes[-1].append(local_t2p_l421_8683cd7679_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l419_2e543eb58d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = value_8.tag
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l418_86f5d81ddc_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l419_2e543eb58d_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l421_8683cd7679_6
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
                    value_19 = local_t2p_l421_8683cd7679_6
                    value_11 = value_19
                local_t2p_l422_e0d8907585_19 = value_11
                _roots.scopes[-1].append(local_t2p_l422_e0d8907585_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l422_e0d8907585_19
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
                        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_27)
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
                value_29 = local_t2p_l422_e0d8907585_19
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
