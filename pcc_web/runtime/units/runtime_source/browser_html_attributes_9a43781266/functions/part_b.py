# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1 = False
def fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1(state, local_t2p_l7695_3b2bd9adbc_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1, unit_1b146fe98089, unit_3fe2d36104ed, unit_466760dbac82, unit_557cc4ea44b0, unit_978244ecfe9e, unit_a3d24487e414, unit_ac2a4879f67a, unit_b4af222421c8, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_4 as unit_b4af222421c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_browser_html_attributes_ts_jsBrow_d6390fbfb1 = True
    with state._heap.frame(state, (local_t2p_l7695_3b2bd9adbc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l7695_3b2bd9adbc_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[6].get() if value_3._addressed & (1 << 6) else value_3._fields[6])
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                local_t2p_l7696_43b9ee3990_5 = value_5
                _roots.scopes[-1].append(local_t2p_l7696_43b9ee3990_5)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7695_3b2bd9adbc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Storage")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_8, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l7697_7ce782073d_11 = value_11
                _roots.scopes[-1].append(local_t2p_l7697_7ce782073d_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l7696_43b9ee3990_5
                value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                value_15 = value_14 != 7
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("t2p: storage requires a Window")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_16)
                        _stmt_stack[-1].append(value_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = _Vector([], 0)
                        local_t2p_l7698_1cfb3dc501_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l7698_1cfb3dc501_18)
                    value_21 = value_20
                local_t2p_l7699_92ab150c65_21 = value_21
                _roots.scopes[-1].append(local_t2p_l7699_92ab150c65_21)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7700_d39496158c_22 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_24 = local_t2p_l7700_d39496158c_22
                            value_25 = local_t2p_l7696_43b9ee3990_5
                            if value_25.tag != 7:
                                raise PortableFault(1, None)
                            value_26 = value_25._read(0)
                            if value_26 is None:
                                raise PortableFault(1, None)
                            value_27 = value_26.get()
                            value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_24 < value_32
                            value_34 = value_33
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = local_t2p_l7696_43b9ee3990_5
                                    if value_35.tag != 7:
                                        raise PortableFault(1, None)
                                    value_36 = value_35._read(0)
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    value_40 = local_t2p_l7700_d39496158c_22
                                    value_41 = value_40
                                    if math.isnan(value_41):
                                        value_41 = 0
                                    elif math.isinf(value_41):
                                        value_41 = ((1 << 64) - 1) if value_41 > 0 else 0
                                    else:
                                        value_41 = int(value_41)
                                    value_42 = int(value_41) & ((1 << 64) - 1)
                                    if value_42 < 0 or value_42 >= len(value_39.cells):
                                        raise PortableFault(1, None)
                                    value_43 = value_39.cells[value_42].get()
                                    local_t2p_l7701_17e4be6839_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l7701_17e4be6839_43)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l7701_17e4be6839_43
                                    if value_45 is None:
                                        raise PortableFault(1, None)
                                    value_46 = value_45.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _storage._read_tag_722c8d56560652(value_47, _roots.operands[-1])
                                    value_49 = value_48 != 4
                                    value_50 = value_49
                                    if not value_49:
                                        value_51 = local_t2p_l7701_17e4be6839_43
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = (value_52._fields[0].get() if value_52._addressed & (1 << 0) else value_52._fields[0])
                                        _stmt_stack[-1].append(value_53)
                                        if value_53.tag != 4:
                                            raise PortableFault(1, None)
                                        value_54 = value_53._read(0)
                                        value_55 = value_54 != "localStorage"
                                        value_56 = value_55
                                        if value_55:
                                            value_57 = local_t2p_l7701_17e4be6839_43
                                            if value_57 is None:
                                                raise PortableFault(1, None)
                                            value_58 = value_57.get()
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                                            _stmt_stack[-1].append(value_59)
                                            if value_59.tag != 4:
                                                raise PortableFault(1, None)
                                            value_60 = value_59._read(0)
                                            value_61 = value_60 != "sessionStorage"
                                            value_56 = value_61
                                        value_50 = value_56
                                    if value_50:
                                        def value_62():
                                            nonlocal local_t2p_l7700_d39496158c_22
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
                                        value_62()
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
                                    value_63 = local_t2p_l7701_17e4be6839_43
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = (value_64._fields[4].get() if value_64._addressed & (1 << 4) else value_64._fields[4])
                                    value_66 = not (value_65)
                                    value_67 = value_66
                                    if not value_66:
                                        value_68 = local_t2p_l7701_17e4be6839_43
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = (value_69._fields[8].get() if value_69._addressed & (1 << 8) else value_69._fields[8])
                                        value_71 = value_70 == ""
                                        value_67 = value_71
                                    if value_67:
                                        def value_72():
                                            nonlocal local_t2p_l7700_d39496158c_22
                                            _stmt_stack.append([])
                                            try:
                                                value_73 = _Cell("t2p: expected an unbound storage descriptor")
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_73)
                                                _stmt_stack[-1].append(value_74)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_72()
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
                                    value_75 = local_t2p_l7701_17e4be6839_43
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                                    if value_77.tag != 4:
                                        raise PortableFault(1, None)
                                    value_78 = value_77._read(0)
                                    local_t2p_l7702_9d726b038f_78 = value_78
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l7697_7ce782073d_11
                                    value_81 = _storage._copy_722c8d56560652(value_80, False)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_82, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    local_t2p_l7703_26b7649aa9_87 = _roots.bind(_Cell(value_87))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_89 = local_t2p_l7703_26b7649aa9_87.get()
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _storage._read_tag_722c8d56560652(value_89, _roots.operands[-1])
                                    value_91 = value_90 == 7
                                    if value_91:
                                        def value_92():
                                            nonlocal local_t2p_l7700_d39496158c_22, local_t2p_l7702_9d726b038f_78
                                            try:
                                                value_93 = None
                                                try:
                                                    value_95 = local_t2p_l7703_26b7649aa9_87.get()
                                                    if value_95.tag != 7:
                                                        raise PortableFault(1, None)
                                                    value_96 = value_95._read(0)
                                                    if value_96 is None:
                                                        raise PortableFault(1, None)
                                                    value_97 = value_96.get()
                                                    value_94 = value_97
                                                except PortableFault as value_98:
                                                    value_93 = value_98
                                                    value_94 = None
                                                if value_93 is not None:
                                                    raise value_93
                                                value_94._cell(10).value = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_92()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_99 = local_t2p_l7699_92ab150c65_21
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    _stmt_stack[-1].append(value_100)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_101 = local_t2p_l7703_26b7649aa9_87.get()
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _storage._copy_722c8d56560652(value_101, False)
                                            _stmt_stack[-1].append(value_102)
                                            def value_103():
                                                nonlocal local_t2p_l7700_d39496158c_22, local_t2p_l7702_9d726b038f_78
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_104 = _Vector([], 0)
                                                        local_t2p_l7704_a467ff8327_104 = _roots.bind(_Cell(value_104))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_106 = _roots.keep(local_t2p_l7704_a467ff8327_104)
                                                    value_107 = value_106
                                                return value_107
                                            value_108 = _roots.keep(value_103())
                                            def value_109():
                                                nonlocal local_t2p_l7700_d39496158c_22, local_t2p_l7702_9d726b038f_78
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_110 = _Vector([], 0)
                                                        local_t2p_l7705_987aeef376_110 = _roots.bind(_Cell(value_110))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_112 = _roots.keep(local_t2p_l7705_987aeef376_110)
                                                    value_113 = value_112
                                                return value_113
                                            value_114 = _roots.keep(value_109())
                                            value_115 = _roots.keep(unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_Storag_e2ce7deb98(value_102, value_108, value_114))
                                            local_t2p_l7706_68fc7b67f8_115 = _roots.bind(_Cell(value_115))
                                        value_117 = _roots.keep(local_t2p_l7706_68fc7b67f8_115)
                                        value_118 = value_117
                                    value_119 = value_100.capacity
                                    try:
                                        value_100.cells.append(_Cell(value_118))
                                        value_120 = len(value_100.cells)
                                        value_100.capacity = value_119 if value_120 <= value_119 else max(value_120, max(1, value_119 * 2))
                                        if value_100.capacity != value_119:
                                            value_100.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                _stmt_stack.append([])
                                try:
                                    value_121 = None
                                    try:
                                        value_123 = local_t2p_l7701_17e4be6839_43
                                        if value_123 is None:
                                            raise PortableFault(1, None)
                                        value_124 = value_123.get()
                                        _stmt_stack[-1].append(value_124)
                                        value_122 = value_124
                                    except PortableFault as value_125:
                                        value_121 = value_125
                                        value_122 = None
                                    value_126 = local_t2p_l7702_9d726b038f_78
                                    value_127 = "get " + value_126
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l7702_9d726b038f_78
                                    value_131 = "function get " + value_130
                                    value_132 = value_131 + "() { [native code] }"
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(False)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(True)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l7696_43b9ee3990_5
                                    value_137 = _storage._copy_722c8d56560652(value_136, False)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = local_t2p_l7703_26b7649aa9_87.get()
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _storage._copy_722c8d56560652(value_139, False)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    def value_142(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_143 = capture0.get()
                                            value_144 = _storage._copy_722c8d56560652(value_143, True)
                                            value_145 = _Cell(value_144)
                                            value_146 = capture1.get()
                                            value_147 = _storage._copy_722c8d56560652(value_146, True)
                                            value_148 = _Cell(value_147)
                                            return value_142(value_145, value_148)
                                        return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a), (state, capture0, capture1,))
                                    value_149 = _roots.keep(value_142(value_138, value_141))
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_128, value_129, value_133, value_134, value_135, value_150)
                                    _stmt_stack[-1].append(value_151)
                                    if value_121 is not None:
                                        raise value_121
                                    value_122._cell(2).value = _storage._store_722c8d56560652(value_122._cell(2).value, value_151)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_152 = None
                                    try:
                                        value_154 = local_t2p_l7701_17e4be6839_43
                                        if value_154 is None:
                                            raise PortableFault(1, None)
                                        value_155 = value_154.get()
                                        value_153 = value_155
                                    except PortableFault as value_156:
                                        value_152 = value_156
                                        value_153 = None
                                    if value_152 is not None:
                                        raise value_152
                                    value_153._cell(8).value = ""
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
                                value_157 = local_t2p_l7700_d39496158c_22
                                value_158 = value_157 + 1.0
                                local_t2p_l7700_d39496158c_22 = value_158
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
                value_159 = local_t2p_l7699_92ab150c65_21
                if value_159 is None:
                    raise PortableFault(1, None)
                value_160 = value_159.get()
                _stmt_stack[-1].append(value_160)
                value_161 = len(value_160.cells)
                value_162 = int(value_161) & ((1 << 64) - 1)
                value_163 = float(value_162)
                value_164 = value_163 != 2.0
                if value_164:
                    _stmt_stack.append([])
                    try:
                        value_165 = _Cell("t2p: missing original storage areas")
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_165)
                        _stmt_stack[-1].append(value_166)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_167 = local_t2p_l7699_92ab150c65_21
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                def value_169(capture0):
                    def invoke(argument1):
                        return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d(state, capture0, _Cell(argument1))
                    def clone():
                        value_170 = capture0.get()
                        value_171 = _Cell(value_170)
                        return value_169(value_171)
                    return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_9ceb5dd24d), (state, capture0,))
                value_172 = _roots.keep(value_169(value_168))
                local_t2p_l7707_08e6383135_172 = value_172
                _roots.scopes[-1].append(local_t2p_l7707_08e6383135_172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_174 = local_t2p_l7697_7ce782073d_11
                value_175 = _storage._copy_722c8d56560652(value_174, False)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("Storage.prototype")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("length")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("get")
                _stmt_stack[-1].append(value_179)
                value_180 = local_t2p_l7707_08e6383135_172
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                def value_182(capture0):
                    def invoke(argument1, argument2):
                        return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_183 = capture0.get()
                        value_184 = value_183.clone() if value_183 is not None else None
                        value_185 = _Cell(value_184)
                        return value_182(value_185)
                    return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_895cb91932), (state, capture0,))
                value_186 = _roots.keep(value_182(value_181))
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_176, value_177, value_178, value_179, value_187)
                _stmt_stack[-1].append(value_188)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_189 = [_Cell(item) for item in ("getItem", "setItem", "removeItem", "clear", "key",)]
                        value_190 = _Vector(value_189, 5)
                        local_t2p_l7708_07aebb5cfc_190 = _roots.bind(_Cell(value_190))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_192 = _roots.keep(local_t2p_l7708_07aebb5cfc_190)
                    value_193 = value_192
                local_t2p_l7709_df400f6eab_193 = value_193
                _roots.scopes[-1].append(local_t2p_l7709_df400f6eab_193)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7710_134ff3ffd3_194 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_196 = local_t2p_l7710_134ff3ffd3_194
                            value_197 = local_t2p_l7709_df400f6eab_193
                            if value_197 is None:
                                raise PortableFault(1, None)
                            value_198 = value_197.get()
                            value_199 = len(value_198.cells)
                            value_200 = int(value_199) & ((1 << 64) - 1)
                            value_201 = float(value_200)
                            value_202 = value_196 < value_201
                            value_203 = value_202
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_203:
                            break
                        try:
                            try:
                                value_204 = local_t2p_l7709_df400f6eab_193
                                if value_204 is None:
                                    raise PortableFault(1, None)
                                value_205 = value_204.get()
                                value_206 = local_t2p_l7710_134ff3ffd3_194
                                value_207 = value_206
                                if math.isnan(value_207):
                                    value_207 = 0
                                elif math.isinf(value_207):
                                    value_207 = ((1 << 64) - 1) if value_207 > 0 else 0
                                else:
                                    value_207 = int(value_207)
                                value_208 = int(value_207) & ((1 << 64) - 1)
                                if value_208 < 0 or value_208 >= len(value_205.cells):
                                    raise PortableFault(1, None)
                                value_209 = value_205.cells[value_208].get()
                                local_t2p_l7711_3eceba7a5d_209 = value_209
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_211 = local_t2p_l7697_7ce782073d_11
                                value_212 = _storage._copy_722c8d56560652(value_211, False)
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell("Storage.prototype")
                                _stmt_stack[-1].append(value_214)
                                value_215 = local_t2p_l7711_3eceba7a5d_209
                                value_216 = _Cell(value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = _Cell("value")
                                _stmt_stack[-1].append(value_217)
                                value_218 = local_t2p_l7707_08e6383135_172
                                value_219 = _Cell(value_218)
                                _stmt_stack[-1].append(value_219)
                                value_220 = local_t2p_l7711_3eceba7a5d_209
                                value_221 = _Cell(value_220)
                                _stmt_stack[-1].append(value_221)
                                def value_222(capture0, capture1):
                                    def invoke(argument2, argument3):
                                        return unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        value_223 = capture0.get()
                                        value_224 = value_223.clone() if value_223 is not None else None
                                        value_225 = _Cell(value_224)
                                        value_226 = capture1.get()
                                        value_227 = _Cell(value_226)
                                        return value_222(value_225, value_227)
                                    return _Function(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3, invoke, clone, state._function_code(unit_b4af222421c8.fn_t2p_rt_browser_html_attributes_ts_t2p_st_858a671dc3), (state, capture0, capture1,))
                                value_228 = _roots.keep(value_222(value_219, value_221))
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_213, value_214, value_216, value_217, value_229)
                                _stmt_stack[-1].append(value_230)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_231 = local_t2p_l7710_134ff3ffd3_194
                                value_232 = value_231 + 1.0
                                local_t2p_l7710_134ff3ffd3_194 = value_232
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e(state, local_t2p_l7749_b92c754a73_0, local_t2p_l7750_515f583112_1, local_t2p_l7751_e6b5b06c58_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e, unit_bc6bfd611a40, unit_c234f01b7e3f, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_3 as unit_c234f01b7e3f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84ae2b961e = True
    with state._heap.frame(state, (local_t2p_l7749_b92c754a73_0, local_t2p_l7750_515f583112_1, local_t2p_l7751_e6b5b06c58_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7751_e6b5b06c58_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._read_tag_722c8d56560652(value_4, _roots.operands[-1])
                value_6 = value_5 != 4
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_8 = local_t2p_l7751_e6b5b06c58_2.get()
                _stmt_stack[-1].append(value_8)
                if value_8.tag != 4:
                    raise PortableFault(1, None)
                value_9 = value_8._read(0)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c234f01b7e3f.fn_t2p_rt_browser_html_attributes_ts_dataNa_4d5b21dbe2(state, value_10)
                local_t2p_l7752_c062c664ab_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l7752_c062c664ab_11
                value_14 = value_13 == ""
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_16 = local_t2p_l7749_b92c754a73_0.get()
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l7750_515f583112_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7752_c062c664ab_11
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_19, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l7753_22956f7e86_24 = value_24
                _roots.scopes[-1].append(local_t2p_l7753_22956f7e86_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l7753_22956f7e86_24
                value_27 = _storage._read_tag_722c8d56560652(value_26, _roots.operands[-1])
                value_28 = value_27 == 1
                if value_28:
                    value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_30)
                    value_29 = value_30
                else:
                    value_31 = local_t2p_l7753_22956f7e86_24
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_29 = value_32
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf(state, local_t2p_l7813_459bf154c0_0, local_t2p_l7814_4765fa51c2_1, local_t2p_l7815_dc36e2673d_2, local_t2p_l7816_9ff81381ff_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_73de096abf = True
    with state._heap.frame(state, (local_t2p_l7813_459bf154c0_0, local_t2p_l7814_4765fa51c2_1, local_t2p_l7815_dc36e2673d_2, local_t2p_l7816_9ff81381ff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l7817_841fe28608_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l7817_841fe28608_5)
                    value_8 = value_7
                local_t2p_l7818_121f081b6e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7818_121f081b6e_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l7814_4765fa51c2_1.get()
                value_11 = value_10 < 0.0
                if value_11:
                    value_13 = local_t2p_l7815_dc36e2673d_2.get()
                    _stmt_stack[-1].append(value_13)
                    value_12 = value_13
                else:
                    value_14 = local_t2p_l7813_459bf154c0_0.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l7814_4765fa51c2_1.get()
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
                local_t2p_l7819_1be0237220_22 = value_12
                _roots.scopes[-1].append(local_t2p_l7819_1be0237220_22)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7820_e521d95c08_23 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_25 = local_t2p_l7820_e521d95c08_23
                            value_26 = local_t2p_l7819_1be0237220_22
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
                                value_33 = local_t2p_l7818_121f081b6e_8
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = local_t2p_l7820_e521d95c08_23
                                        local_t2p_l7821_0154f2f969_35 = value_35
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = local_t2p_l7821_0154f2f969_35
                                    value_38 = value_37 == 0.0
                                    if value_38:
                                        value_39 = "0"
                                    else:
                                        value_40 = local_t2p_l7821_0154f2f969_35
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
                                value_46 = local_t2p_l7820_e521d95c08_23
                                value_47 = value_46 + 1.0
                                local_t2p_l7820_e521d95c08_23 = value_47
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
                value_48 = local_t2p_l7818_121f081b6e_8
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488(state, local_t2p_l7856_022a8e2001_0, local_t2p_l7857_7d4208fd08_1, local_t2p_l7858_dd7ef2a860_2, local_t2p_l7859_4ac98fe386_3, local_t2p_l7860_569a3c4e97_4):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488, unit_97cda5313dde, unit_c6954235e807, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_79d570f488 = True
    with state._heap.frame(state, (local_t2p_l7856_022a8e2001_0, local_t2p_l7857_7d4208fd08_1, local_t2p_l7858_dd7ef2a860_2, local_t2p_l7859_4ac98fe386_3, local_t2p_l7860_569a3c4e97_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7856_022a8e2001_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7859_4ac98fe386_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._copy_722c8d56560652(value_8, False)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_7, value_10)
                local_t2p_l7861_05f8dc639c_11 = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l7857_7d4208fd08_1.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = len(value_14.cells)
                        value_16 = int(value_15) & ((1 << 64) - 1)
                        value_17 = float(value_16)
                        value_18 = local_t2p_l7861_05f8dc639c_11
                        value_19 = value_17 <= value_18
                        value_20 = value_19
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_20:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l7857_7d4208fd08_1.get()
                            _stmt_stack[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                            _stmt_stack[-1].append(value_23)
                            value_24 = value_22.capacity
                            try:
                                value_22.cells.append(_Cell(value_23))
                                value_25 = len(value_22.cells)
                                value_22.capacity = value_24 if value_25 <= value_24 else max(value_25, max(1, value_24 * 2))
                                if value_22.capacity != value_24:
                                    value_22.owner = object()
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
                value_26 = local_t2p_l7857_7d4208fd08_1.get()
                _stmt_stack[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7861_05f8dc639c_11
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
                _stmt_stack[-1].append(value_31)
                value_32 = _storage._read_tag_722c8d56560652(value_31, _roots.operands[-1])
                value_33 = value_32 == 0
                if value_33:
                    _stmt_stack.append([])
                    try:
                        value_34 = None
                        try:
                            value_36 = local_t2p_l7857_7d4208fd08_1.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_35 = value_37
                        except PortableFault as value_38:
                            value_34 = value_38
                            value_35 = None
                        value_39 = local_t2p_l7861_05f8dc639c_11
                        value_40 = value_39
                        if math.isnan(value_40):
                            value_40 = 0
                        elif math.isinf(value_40):
                            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                        else:
                            value_40 = int(value_40)
                        value_41 = int(value_40) & ((1 << 64) - 1)
                        value_42 = local_t2p_l7856_022a8e2001_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l7861_05f8dc639c_11
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l7858_dd7ef2a860_2.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_datase_22d04f7644(state, value_43, value_45, value_48)
                        _stmt_stack[-1].append(value_49)
                        if value_34 is not None:
                            raise value_34
                        if value_41 < 0 or value_41 >= len(value_35.cells):
                            raise PortableFault(1, None)
                        value_35.cells[value_41].value = _storage._store_722c8d56560652(value_35.cells[value_41].value, value_49)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l7857_7d4208fd08_1.get()
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                value_52 = local_t2p_l7861_05f8dc639c_11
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
                value_56 = _storage._copy_722c8d56560652(value_55, False)
                _roots.operands[0].append(value_56)
                return value_56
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15(state, local_t2p_l7909_602c2548d6_0, local_t2p_l7910_bb93d91b78_1, local_t2p_l7911_e39a7e2409_2, local_t2p_l7912_2fdc8c6461_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15, unit_ac73ed8aef22, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_ff11478e15 = True
    with state._heap.frame(state, (local_t2p_l7909_602c2548d6_0, local_t2p_l7910_bb93d91b78_1, local_t2p_l7911_e39a7e2409_2, local_t2p_l7912_2fdc8c6461_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7912_2fdc8c6461_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._read_tag_722c8d56560652(value_5, _roots.operands[-1])
                value_7 = value_6 != 4
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_9 = local_t2p_l7912_2fdc8c6461_3.get()
                _stmt_stack[-1].append(value_9)
                if value_9.tag != 4:
                    raise PortableFault(1, None)
                value_10 = value_9._read(0)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_arrayIndex_51256____0b201fdadf(state, value_11)
                local_t2p_l7913_f6d1d7e8ef_12 = value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l7913_f6d1d7e8ef_12
                value_15 = value_14 >= 0.0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l7913_f6d1d7e8ef_12
                        value_17 = local_t2p_l7911_e39a7e2409_2.get()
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
                            value_28 = local_t2p_l7909_602c2548d6_0.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l7911_e39a7e2409_2.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l7913_f6d1d7e8ef_12
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_31 = value_28.invoke(value_29, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_27 = value_31
                        else:
                            value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_33 = local_t2p_l7912_2fdc8c6461_3.get()
                _stmt_stack[-1].append(value_33)
                if value_33.tag != 4:
                    raise PortableFault(1, None)
                value_34 = value_33._read(0)
                value_35 = value_34 == "length"
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l7912_2fdc8c6461_3.get()
                    _stmt_stack[-1].append(value_37)
                    if value_37.tag != 4:
                        raise PortableFault(1, None)
                    value_38 = value_37._read(0)
                    value_39 = value_38 == "item"
                    value_36 = value_39
                value_40 = value_36
                if not value_36:
                    value_41 = local_t2p_l7912_2fdc8c6461_3.get()
                    _stmt_stack[-1].append(value_41)
                    if value_41.tag != 4:
                        raise PortableFault(1, None)
                    value_42 = value_41._read(0)
                    value_43 = value_42 == "getNamedItem"
                    value_40 = value_43
                value_44 = value_40
                if not value_40:
                    value_45 = local_t2p_l7912_2fdc8c6461_3.get()
                    _stmt_stack[-1].append(value_45)
                    if value_45.tag != 4:
                        raise PortableFault(1, None)
                    value_46 = value_45._read(0)
                    value_47 = value_46 == "constructor"
                    value_44 = value_47
                if value_44:
                    _stmt_stack.append([])
                    try:
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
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
                value_49 = local_t2p_l7910_bb93d91b78_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7911_e39a7e2409_2.get()
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7912_2fdc8c6461_3.get()
                _stmt_stack[-1].append(value_51)
                if value_51.tag != 4:
                    raise PortableFault(1, None)
                value_52 = value_51._read(0)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_53 = value_49.invoke(value_50, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l7914_8819eec232_53 = value_53
                _roots.scopes[-1].append(local_t2p_l7914_8819eec232_53)
            except (_Return, _Thrown) as _stmt_error:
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
                value_55 = local_t2p_l7914_8819eec232_53
                value_56 = _storage._read_tag_722c8d56560652(value_55, _roots.operands[-1])
                value_57 = value_56 == 1
                if value_57:
                    value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                    _stmt_stack[-1].append(value_59)
                    value_58 = value_59
                else:
                    value_60 = local_t2p_l7914_8819eec232_53
                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                    _stmt_stack[-1].append(value_61)
                    value_58 = value_61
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff(state, local_t2p_l7948_0ec0de14a6_0, local_t2p_l7949_e28ab1333f_1, local_t2p_l7950_8049cf60d5_2, local_t2p_l7951_e51704fb56_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff, unit_4d89f1d7a209, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_95c11e98ff = True
    with state._heap.frame(state, (local_t2p_l7948_0ec0de14a6_0, local_t2p_l7949_e28ab1333f_1, local_t2p_l7950_8049cf60d5_2, local_t2p_l7951_e51704fb56_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7948_0ec0de14a6_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7950_8049cf60d5_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_8 = value_5.invoke(value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7952_cacfc82b09_8 = value_8
                _roots.scopes[-1].append(local_t2p_l7952_cacfc82b09_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l7951_e51704fb56_3.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_14 == 0.0
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Failed to execute 'item' on 'NamedNodeMap': 1 argument required, but only 0 present.")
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
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l7949_e28ab1333f_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7952_cacfc82b09_8
                value_20 = local_t2p_l7951_e51704fb56_3.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = 0.0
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
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsToUint32_166147____3933869d27(state, value_26)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_28 = value_18.invoke(value_19, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a(state, local_t2p_l7970_929031bd6a_0, local_t2p_l7971_ec3bdb1dc9_1, local_t2p_l7972_3fac254a68_2, local_t2p_l7973_9765da5ed3_3, local_t2p_l7974_3afcfe0aa0_4, local_t2p_l7975_4ee0526cbd_5):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_1ac5cff03a = True
    with state._heap.frame(state, (local_t2p_l7970_929031bd6a_0, local_t2p_l7971_ec3bdb1dc9_1, local_t2p_l7972_3fac254a68_2, local_t2p_l7973_9765da5ed3_3, local_t2p_l7974_3afcfe0aa0_4, local_t2p_l7975_4ee0526cbd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7974_3afcfe0aa0_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._read_tag_722c8d56560652(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l7974_3afcfe0aa0_4.get()
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l7974_3afcfe0aa0_4.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = _storage._copy_722c8d56560652(value_15, False)
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l7970_929031bd6a_0.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = _storage._copy_722c8d56560652(value_18, False)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_17, value_20)
                    value_22 = not (value_21)
                    value_14 = value_22
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_23 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                    except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l7971_ec3bdb1dc9_1.get()
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _roots.operands[0].append(value_26)
                return value_26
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
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c(state, local_t2p_l7996_b8614f8534_0, local_t2p_l7997_61c25222e7_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c = True
    with state._heap.frame(state, (local_t2p_l7996_b8614f8534_0, local_t2p_l7997_61c25222e7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l7998_f0fb535974_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l7998_f0fb535974_3)
                    value_6 = value_5
                local_t2p_l7999_b0bfd190a9_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7999_b0bfd190a9_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l7997_61c25222e7_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l7996_b8614f8534_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l7997_61c25222e7_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l7999_b0bfd190a9_6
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
                    value_19 = local_t2p_l7999_b0bfd190a9_6
                    value_11 = value_19
                local_t2p_l8000_5da6baef57_19 = value_11
                _roots.scopes[-1].append(local_t2p_l8000_5da6baef57_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l8000_5da6baef57_19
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
                value_29 = local_t2p_l8000_5da6baef57_19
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
