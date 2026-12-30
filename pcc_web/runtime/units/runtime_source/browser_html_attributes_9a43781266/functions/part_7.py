# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6 = False
def fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6(state, local_t2p_l7712_3aae2518b3_0):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_html_attributes_ts_childr_79a150b6e6 = True
    with state._heap.frame(state, (local_t2p_l7712_3aae2518b3_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l7712_3aae2518b3_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                local_t2p_l7713_d05b820db2_6 = _roots.bind(_Cell(value_6))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_8 = local_t2p_l7712_3aae2518b3_0.get()
                _stmt_stack[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _stmt_stack[-1].append(value_9)
                value_10 = (value_9._fields[2].get() if value_9._addressed & (1 << 2) else value_9._fields[2])
                value_11 = local_t2p_l7713_d05b820db2_6.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[5].get() if value_12._addressed & (1 << 5) else value_12._fields[5])
                value_14 = value_10 != value_13
                if value_14:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l7713_d05b820db2_6.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l7712_3aae2518b3_0.get()
                            _stmt_stack[-1].append(value_17)
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_16, value_20)
                            _stmt_stack[-1].append(value_21)
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = (value_22._fields[6].get() if value_22._addressed & (1 << 6) else value_22._fields[6])
                            _stmt_stack[-1].append(value_23)
                            local_t2p_l7714_b828162b5b_23 = _roots.bind(_Cell(value_23))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_25 = None
                            try:
                                value_27 = local_t2p_l7712_3aae2518b3_0.get()
                                _stmt_stack[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _stmt_stack[-1].append(value_28)
                                value_26 = value_28
                            except PortableFault as value_29:
                                value_25 = value_29
                                value_26 = None
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = _Vector([], 0)
                                    local_t2p_l7715_ed1cb15100_30 = _roots.bind(_Cell(value_30))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = _roots.keep(local_t2p_l7715_ed1cb15100_30)
                                value_33 = value_32
                            if value_25 is not None:
                                raise value_25
                            value_26._cell(3).value = value_33
                        except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l7716_327f12c450_33 = 0.0
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_35 = local_t2p_l7716_327f12c450_33
                                        value_36 = local_t2p_l7714_b828162b5b_23.get()
                                        if value_36 is None:
                                            raise PortableFault(1, None)
                                        value_37 = value_36.get()
                                        value_38 = len(value_37.cells)
                                        value_39 = int(value_38) & ((1 << 64) - 1)
                                        value_40 = float(value_39)
                                        value_41 = value_35 < value_40
                                        value_42 = value_41
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_42:
                                        break
                                    try:
                                        def value_43():
                                            nonlocal local_t2p_l7716_327f12c450_33
                                            with _roots.heap.statement_context:
                                                value_44 = local_t2p_l7713_d05b820db2_6.get()
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = local_t2p_l7714_b828162b5b_23.get()
                                                _stmt_stack[-1].append(value_46)
                                                if value_46 is None:
                                                    raise PortableFault(1, None)
                                                value_47 = value_46.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = local_t2p_l7716_327f12c450_33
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
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_45, value_52)
                                                _stmt_stack[-1].append(value_53)
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                                value_56 = value_55 != ""
                                                if value_56:
                                                    with _roots.heap.statement_context:
                                                        value_57 = local_t2p_l7712_3aae2518b3_0.get()
                                                        _stmt_stack[-1].append(value_57)
                                                        if value_57 is None:
                                                            raise PortableFault(1, None)
                                                        value_58 = value_57.get()
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = (value_58._fields[3].get() if value_58._addressed & (1 << 3) else value_58._fields[3])
                                                        _stmt_stack[-1].append(value_59)
                                                        if value_59 is None:
                                                            raise PortableFault(1, None)
                                                        value_60 = value_59.get()
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = local_t2p_l7714_b828162b5b_23.get()
                                                        _stmt_stack[-1].append(value_61)
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = local_t2p_l7716_327f12c450_33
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
                                                        value_67 = value_60.capacity
                                                        try:
                                                            value_60.cells.append(_Cell(value_66))
                                                            value_68 = len(value_60.cells)
                                                            value_60.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                                                            if value_60.capacity != value_67:
                                                                value_60.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                else:
                                                    pass
                                        value_43()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        def value_69():
                                            nonlocal local_t2p_l7716_327f12c450_33
                                            try:
                                                value_70 = local_t2p_l7716_327f12c450_33
                                                value_71 = value_70 + 1.0
                                                local_t2p_l7716_327f12c450_33 = value_71
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_69()
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                        try:
                            value_72 = None
                            try:
                                value_74 = local_t2p_l7712_3aae2518b3_0.get()
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                value_73 = value_75
                            except PortableFault as value_76:
                                value_72 = value_76
                                value_73 = None
                            value_77 = local_t2p_l7713_d05b820db2_6.get()
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            value_79 = (value_78._fields[5].get() if value_78._addressed & (1 << 5) else value_78._fields[5])
                            if value_72 is not None:
                                raise value_72
                            value_73._cell(2).value = value_79
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_80 = local_t2p_l7712_3aae2518b3_0.get()
                if value_80 is None:
                    raise PortableFault(1, None)
                value_81 = value_80.get()
                value_82 = (value_81._fields[3].get() if value_81._addressed & (1 << 3) else value_81._fields[3])
                _roots.operands[0].append(value_82)
                return value_82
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

_linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906 = False
def fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906(state, local_t2p_l7725_a1f09b7142_0) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906, unit_0aef2788fb05, unit_0b24df48531e, unit_1b146fe98089, unit_3fe2d36104ed, unit_557cc4ea44b0, unit_63336971e538, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c4871a41a0ae, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_9 as unit_3fe2d36104ed
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_b as unit_63336971e538
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_html_attributes_ts_elemen_976bd8a906 = True
    with state._heap.frame(state, (local_t2p_l7725_a1f09b7142_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l7726_0ca7d3bdff_2 = value_2
                _roots.scopes[-1].append(local_t2p_l7726_0ca7d3bdff_2)
            except (_Return, _Thrown) as _stmt_error:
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
                value_4 = _roots.keep(_WeakMap(state._heap))
                local_t2p_l7727_6de2ffa9dc_4 = value_4
                _roots.scopes[-1].append(local_t2p_l7727_6de2ffa9dc_4)
            except (_Return, _Thrown) as _stmt_error:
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
                value_6 = local_t2p_l7725_a1f09b7142_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("HTMLCollection")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l7728_b2a456ae1a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l7728_b2a456ae1a_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l7727_6de2ffa9dc_4
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1):
                        return unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c(state, capture0, _Cell(argument1))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c, invoke, clone, state._function_code(unit_63336971e538.fn_t2p_rt_browser_html_attributes_ts_t2p_st_8e63656b6c), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                local_t2p_l7729_43b2a47983_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l7725_a1f09b7142_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7726_0ca7d3bdff_2
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7727_6de2ffa9dc_4
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7728_b2a456ae1a_10
                value_26 = _storage._copy_722c8d56560652(value_25, False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture3.get()
                        value_36 = _storage._copy_722c8d56560652(value_35, True)
                        value_37 = _Cell(value_36)
                        return value_28(value_30, value_32, value_34, value_37)
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a), (state, capture0, capture1, capture2, capture3,))
                value_38 = _roots.keep(value_28(value_20, value_22, value_24, value_27))
                local_t2p_l7730_7b17b98268_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = _Cell("Element")
                        value_41 = _Cell("Document")
                        value_42 = _Cell("DocumentFragment")
                        value_43 = _Vector([value_40, value_41, value_42], 3)
                        local_t2p_l7731_9b95b83e3c_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l7731_9b95b83e3c_43)
                    value_46 = value_45
                local_t2p_l7732_186dda14ec_46 = value_46
                _roots.scopes[-1].append(local_t2p_l7732_186dda14ec_46)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = [_Cell(item) for item in ("children", "childElementCount", "firstElementChild", "lastElementChild",)]
                        value_49 = _Vector(value_48, 4)
                        local_t2p_l7733_ea7942a133_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l7733_ea7942a133_49)
                    value_52 = value_51
                local_t2p_l7734_5feff3cfc7_52 = _roots.bind(_Cell(value_52))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7735_805441fb0f_53 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_55 = local_t2p_l7735_805441fb0f_53
                            value_56 = local_t2p_l7732_186dda14ec_46
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            value_58 = len(value_57.cells)
                            value_59 = int(value_58) & ((1 << 64) - 1)
                            value_60 = float(value_59)
                            value_61 = value_55 < value_60
                            value_62 = value_61
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_62:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_63 = local_t2p_l7732_186dda14ec_46
                                    if value_63 is None:
                                        raise PortableFault(1, None)
                                    value_64 = value_63.get()
                                    value_65 = local_t2p_l7735_805441fb0f_53
                                    value_66 = value_65
                                    if math.isnan(value_66):
                                        value_66 = 0
                                    elif math.isinf(value_66):
                                        value_66 = ((1 << 64) - 1) if value_66 > 0 else 0
                                    else:
                                        value_66 = int(value_66)
                                    value_67 = int(value_66) & ((1 << 64) - 1)
                                    if value_67 < 0 or value_67 >= len(value_64.cells):
                                        raise PortableFault(1, None)
                                    value_68 = value_64.cells[value_67].get()
                                    local_t2p_l7736_f8543ccd3b_68 = value_68
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l7725_a1f09b7142_0.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l7736_f8543ccd3b_68
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(True)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__def2b30991(state, value_71, value_73, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    local_t2p_l7737_a6d180136e_75 = _roots.bind(_Cell(value_75))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l7738_0d8bed4ccd_76 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_78 = local_t2p_l7738_0d8bed4ccd_76
                                                value_79 = local_t2p_l7734_5feff3cfc7_52.get()
                                                if value_79 is None:
                                                    raise PortableFault(1, None)
                                                value_80 = value_79.get()
                                                value_81 = len(value_80.cells)
                                                value_82 = int(value_81) & ((1 << 64) - 1)
                                                value_83 = float(value_82)
                                                value_84 = value_78 < value_83
                                                value_85 = value_84
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_85:
                                                break
                                            try:
                                                def value_86():
                                                    nonlocal local_t2p_l7735_805441fb0f_53, local_t2p_l7736_f8543ccd3b_68, local_t2p_l7738_0d8bed4ccd_76
                                                    try:
                                                        value_87 = local_t2p_l7734_5feff3cfc7_52.get()
                                                        if value_87 is None:
                                                            raise PortableFault(1, None)
                                                        value_88 = value_87.get()
                                                        value_89 = local_t2p_l7738_0d8bed4ccd_76
                                                        value_90 = value_89
                                                        if math.isnan(value_90):
                                                            value_90 = 0
                                                        elif math.isinf(value_90):
                                                            value_90 = ((1 << 64) - 1) if value_90 > 0 else 0
                                                        else:
                                                            value_90 = int(value_90)
                                                        value_91 = int(value_90) & ((1 << 64) - 1)
                                                        if value_91 < 0 or value_91 >= len(value_88.cells):
                                                            raise PortableFault(1, None)
                                                        value_92 = value_88.cells[value_91].get()
                                                        local_t2p_l7739_cdf8c1b8bf_92 = value_92
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l7737_a6d180136e_75.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _storage._copy_722c8d56560652(value_94, False)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = local_t2p_l7736_f8543ccd3b_68
                                                        value_98 = value_97 + ".prototype"
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = local_t2p_l7739_cdf8c1b8bf_92
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell("get")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = local_t2p_l7729_43b2a47983_17.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = local_t2p_l7730_7b17b98268_38.get()
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = local_t2p_l7736_f8543ccd3b_68
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = local_t2p_l7739_cdf8c1b8bf_92
                                                        value_110 = _Cell(value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        def value_111(capture0, capture1, capture2, capture3):
                                                            def invoke(argument4, argument5):
                                                                return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
                                                            def clone():
                                                                value_112 = capture0.get()
                                                                value_113 = value_112.clone() if value_112 is not None else None
                                                                value_114 = _Cell(value_113)
                                                                value_115 = capture1.get()
                                                                value_116 = value_115.clone() if value_115 is not None else None
                                                                value_117 = _Cell(value_116)
                                                                value_118 = capture2.get()
                                                                value_119 = _Cell(value_118)
                                                                value_120 = capture3.get()
                                                                value_121 = _Cell(value_120)
                                                                return value_111(value_114, value_117, value_119, value_121)
                                                            return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_96fd1c869e), (state, capture0, capture1, capture2, capture3,))
                                                        value_122 = _roots.keep(value_111(value_104, value_106, value_108, value_110))
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_96, value_99, value_101, value_102, value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                value_86()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_125():
                                                    nonlocal local_t2p_l7735_805441fb0f_53, local_t2p_l7736_f8543ccd3b_68, local_t2p_l7738_0d8bed4ccd_76
                                                    try:
                                                        value_126 = local_t2p_l7738_0d8bed4ccd_76
                                                        value_127 = value_126 + 1.0
                                                        local_t2p_l7738_0d8bed4ccd_76 = value_127
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_125()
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
                                value_128 = local_t2p_l7735_805441fb0f_53
                                value_129 = value_128 + 1.0
                                local_t2p_l7735_805441fb0f_53 = value_129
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
                value_130 = local_t2p_l7728_b2a456ae1a_10
                value_131 = _storage._copy_722c8d56560652(value_130, False)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell("HTMLCollection.prototype")
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("length")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("get")
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l7729_43b2a47983_17.get()
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                def value_138(capture0):
                    def invoke(argument1, argument2):
                        return unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_139 = capture0.get()
                        value_140 = value_139.clone() if value_139 is not None else None
                        value_141 = _Cell(value_140)
                        return value_138(value_141)
                    return _Function(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b, invoke, clone, state._function_code(unit_3fe2d36104ed.fn_t2p_rt_browser_html_attributes_ts_t2p_st_edfbd9138b), (state, capture0,))
                value_142 = _roots.keep(value_138(value_137))
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_132, value_133, value_134, value_135, value_143)
                _stmt_stack[-1].append(value_144)
            except (_Return, _Thrown) as _stmt_error:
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
                value_145 = local_t2p_l7728_b2a456ae1a_10
                value_146 = _storage._copy_722c8d56560652(value_145, False)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("HTMLCollection.prototype")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell("item")
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("value")
                _stmt_stack[-1].append(value_150)
                value_151 = local_t2p_l7729_43b2a47983_17.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                def value_153(capture0):
                    def invoke(argument1, argument2):
                        return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_154 = capture0.get()
                        value_155 = value_154.clone() if value_154 is not None else None
                        value_156 = _Cell(value_155)
                        return value_153(value_156)
                    return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_f508fb53a1), (state, capture0,))
                value_157 = _roots.keep(value_153(value_152))
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_147, value_148, value_149, value_150, value_158)
                _stmt_stack[-1].append(value_159)
            except (_Return, _Thrown) as _stmt_error:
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
                value_160 = local_t2p_l7728_b2a456ae1a_10
                value_161 = _storage._copy_722c8d56560652(value_160, False)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("HTMLCollection.prototype")
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell("namedItem")
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("value")
                _stmt_stack[-1].append(value_165)
                value_166 = local_t2p_l7729_43b2a47983_17.get()
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                def value_168(capture0):
                    def invoke(argument1, argument2):
                        return unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_169 = capture0.get()
                        value_170 = value_169.clone() if value_169 is not None else None
                        value_171 = _Cell(value_170)
                        return value_168(value_171)
                    return _Function(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21, invoke, clone, state._function_code(unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_t2p_st_529f100d21), (state, capture0,))
                value_172 = _roots.keep(value_168(value_167))
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_162, value_163, value_164, value_165, value_173)
                _stmt_stack[-1].append(value_174)
            except (_Return, _Thrown) as _stmt_error:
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
                value_175 = _Cell("iterator")
                _stmt_stack[-1].append(value_175)
                value_176 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsWellKnownSymbol_120132__2f20e87823(state, value_175)
                _stmt_stack[-1].append(value_176)
                local_t2p_l7740_55d08ec6a1_176 = value_176
                _roots.scopes[-1].append(local_t2p_l7740_55d08ec6a1_176)
            except (_Return, _Thrown) as _stmt_error:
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
                value_178 = local_t2p_l7728_b2a456ae1a_10
                value_179 = _storage._read_tag_722c8d56560652(value_178, _roots.operands[-1])
                value_180 = value_179 == 7
                if value_180:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l7741_a932d2d956_180 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_182 = local_t2p_l7741_a932d2d956_180
                                    value_183 = local_t2p_l7728_b2a456ae1a_10
                                    if value_183.tag != 7:
                                        raise PortableFault(1, None)
                                    value_184 = value_183._read(0)
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    value_186 = (value_185._fields[3].get() if value_185._addressed & (1 << 3) else value_185._fields[3])
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    value_188 = len(value_187.cells)
                                    value_189 = int(value_188) & ((1 << 64) - 1)
                                    value_190 = float(value_189)
                                    value_191 = value_182 < value_190
                                    value_192 = value_191
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_192:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_193 = local_t2p_l7728_b2a456ae1a_10
                                            if value_193.tag != 7:
                                                raise PortableFault(1, None)
                                            value_194 = value_193._read(0)
                                            if value_194 is None:
                                                raise PortableFault(1, None)
                                            value_195 = value_194.get()
                                            value_196 = (value_195._fields[3].get() if value_195._addressed & (1 << 3) else value_195._fields[3])
                                            if value_196 is None:
                                                raise PortableFault(1, None)
                                            value_197 = value_196.get()
                                            value_198 = local_t2p_l7741_a932d2d956_180
                                            value_199 = value_198
                                            if math.isnan(value_199):
                                                value_199 = 0
                                            elif math.isinf(value_199):
                                                value_199 = ((1 << 64) - 1) if value_199 > 0 else 0
                                            else:
                                                value_199 = int(value_199)
                                            value_200 = int(value_199) & ((1 << 64) - 1)
                                            if value_200 < 0 or value_200 >= len(value_197.cells):
                                                raise PortableFault(1, None)
                                            value_201 = value_197.cells[value_200].get()
                                            local_t2p_l7742_d2b30c471c_201 = _roots.bind(_Cell(value_201))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_203 = local_t2p_l7742_d2b30c471c_201.get()
                                            _stmt_stack[-1].append(value_203)
                                            if value_203 is None:
                                                raise PortableFault(1, None)
                                            value_204 = value_203.get()
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = (value_204._fields[0].get() if value_204._addressed & (1 << 0) else value_204._fields[0])
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _storage._copy_722c8d56560652(value_205, False)
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = _Cell(value_206)
                                            _stmt_stack[-1].append(value_207)
                                            value_208 = local_t2p_l7740_55d08ec6a1_176
                                            value_209 = _storage._copy_722c8d56560652(value_208, False)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_207, value_210)
                                            if value_211:
                                                def value_212():
                                                    nonlocal local_t2p_l7741_a932d2d956_180
                                                    with _roots.heap.statement_context:
                                                        value_213 = None
                                                        try:
                                                            value_215 = local_t2p_l7742_d2b30c471c_201.get()
                                                            _stmt_stack[-1].append(value_215)
                                                            if value_215 is None:
                                                                raise PortableFault(1, None)
                                                            value_216 = value_215.get()
                                                            _stmt_stack[-1].append(value_216)
                                                            value_214 = value_216
                                                        except PortableFault as value_217:
                                                            value_213 = value_217
                                                            value_214 = None
                                                        value_218 = state.global_t2p_rt_core_ts_arrayPrototype_64372____267dc5f4f2.get()
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = _Cell("values")
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_221, value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        if value_213 is not None:
                                                            raise value_213
                                                        value_214._cell(1).value = _storage._store_722c8d56560652(value_214._cell(1).value, value_223)
                                                    try:
                                                        value_224 = None
                                                        try:
                                                            value_226 = local_t2p_l7742_d2b30c471c_201.get()
                                                            if value_226 is None:
                                                                raise PortableFault(1, None)
                                                            value_227 = value_226.get()
                                                            value_225 = value_227
                                                        except PortableFault as value_228:
                                                            value_224 = value_228
                                                            value_225 = None
                                                        if value_224 is not None:
                                                            raise value_224
                                                        value_225._cell(8).value = ""
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_212()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_229 = local_t2p_l7741_a932d2d956_180
                                        value_230 = value_229 + 1.0
                                        local_t2p_l7741_a932d2d956_180 = value_230
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951(state, local_t2p_l7784_46d72c7400_0, local_t2p_l7785_9199fbdfd5_1) -> float:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_c6954235e807
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_15cbb51951 = True
    with state._heap.frame(state, (local_t2p_l7784_46d72c7400_0, local_t2p_l7785_9199fbdfd5_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7784_46d72c7400_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7785_9199fbdfd5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_4, value_7)
                local_t2p_l7786_6e2e33abf2_8 = value_8
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l7784_46d72c7400_0.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7786_6e2e33abf2_8
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                value_19 = value_18 != "meta"
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_20)
                        _stmt_stack[-1].append(value_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = -(1.0)
                        return value_22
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
                value_23 = local_t2p_l7786_6e2e33abf2_8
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6(state, local_t2p_l7869_88cf724790_0, local_t2p_l7870_9c1d6b625a_1, local_t2p_l7871_67f8e8e126_2, local_t2p_l7872_eb898a28a4_3):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6, unit_978244ecfe9e, unit_bc6bfd611a40, unit_c6954235e807, unit_d4a918f8e741, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_e as unit_c6954235e807
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_4de3f5fea6 = True
    with state._heap.frame(state, (local_t2p_l7869_88cf724790_0, local_t2p_l7870_9c1d6b625a_1, local_t2p_l7871_67f8e8e126_2, local_t2p_l7872_eb898a28a4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7869_88cf724790_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7871_67f8e8e126_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_c6954235e807.fn_t2p_rt_browser_html_attributes_ts_index__ee6a101d64(state, value_6, value_9)
                local_t2p_l7873_825d5258ba_10 = value_10
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l7872_eb898a28a4_3.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = len(value_13.cells)
                value_15 = int(value_14) & ((1 << 64) - 1)
                value_16 = float(value_15)
                value_17 = value_16 == 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("t2p: direct HTML attribute setter needs its missing-argument protocol")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l7872_eb898a28a4_3.get()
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
                value_27 = local_t2p_l7870_9c1d6b625a_1.get()
                value_28 = "Failed to set the '" + value_27
                value_29 = value_28 + "' property on 'HTMLElement': "
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_26, value_30)
                local_t2p_l7874_53142335e5_31 = value_31
            except (_Return, _Thrown) as _stmt_error:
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
                value_33 = local_t2p_l7869_88cf724790_0.get()
                _stmt_stack[-1].append(value_33)
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                _stmt_stack[-1].append(value_34)
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7873_825d5258ba_10
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7870_9c1d6b625a_1.get()
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7874_53142335e5_31
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_38fa90387d(state, value_36, value_38, value_40, value_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_44)
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d(state, local_t2p_l7875_2e99d4e9de_0, local_t2p_l7876_ba3b293b5c_1, local_t2p_l7877_fcaca65036_2):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d, unit_0aef2788fb05, unit_557cc4ea44b0, unit_bc6bfd611a40, unit_c4871a41a0ae, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_c as unit_0aef2788fb05
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b9eea9726d = True
    with state._heap.frame(state, (local_t2p_l7875_2e99d4e9de_0, local_t2p_l7876_ba3b293b5c_1, local_t2p_l7877_fcaca65036_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7875_2e99d4e9de_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7876_ba3b293b5c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Document")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_5, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l7875_2e99d4e9de_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_0aef2788fb05.fn_t2p_rt_browser_html_attributes_ts_title__a9ffe2d847(state, value_12, value_13)
                local_t2p_l7878_76a98e69c8_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l7878_76a98e69c8_14
                value_17 = value_16 < 0.0
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        _roots.operands[0].append(value_19)
                        return value_19
                    except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l7875_2e99d4e9de_0.get()
                _stmt_stack[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _stmt_stack[-1].append(value_21)
                value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l7878_76a98e69c8_14
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomTextContent__7afe8ef962(state, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l7879_7330543e61_26 = value_26
                _roots.scopes[-1].append(local_t2p_l7879_7330543e61_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l7879_7330543e61_26
                value_29 = _storage._read_tag_722c8d56560652(value_28, _roots.operands[-1])
                value_30 = value_29 == 4
                if value_30:
                    value_32 = local_t2p_l7879_7330543e61_26
                    if value_32.tag != 4:
                        raise PortableFault(1, None)
                    value_33 = value_32._read(0)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_collap_d17b64a1be(state, value_34)
                    value_31 = value_35
                else:
                    value_31 = ""
                value_36 = _Cell(value_31)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950(state, local_t2p_l7887_5cf7dc1257_0, local_t2p_l7888_dedd491cd2_1):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_84b1b0c950 = True
    with state._heap.frame(state, (local_t2p_l7887_5cf7dc1257_0, local_t2p_l7888_dedd491cd2_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l7889_6176ea02c3_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_5 = _roots.keep(local_t2p_l7889_6176ea02c3_3)
                    value_6 = value_5
                local_t2p_l7890_aafe8921c2_6 = value_6
                _roots.scopes[-1].append(local_t2p_l7890_aafe8921c2_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l7888_dedd491cd2_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _storage._read_tag_722c8d56560652(value_8, _roots.operands[-1])
                value_10 = value_9 == 7
                if value_10:
                    value_12 = local_t2p_l7887_5cf7dc1257_0.get()
                    _stmt_stack[-1].append(value_12)
                    value_13 = local_t2p_l7888_dedd491cd2_1.get()
                    _stmt_stack[-1].append(value_13)
                    if value_13.tag != 7:
                        raise PortableFault(1, None)
                    value_14 = value_13._read(0)
                    _stmt_stack[-1].append(value_14)
                    value_15 = local_t2p_l7890_aafe8921c2_6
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
                    value_19 = local_t2p_l7890_aafe8921c2_6
                    value_11 = value_19
                local_t2p_l7891_525eedefd9_19 = value_11
                _roots.scopes[-1].append(local_t2p_l7891_525eedefd9_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l7891_525eedefd9_19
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
                value_29 = local_t2p_l7891_525eedefd9_19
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14(state, local_t2p_l7958_3080726ecd_0, local_t2p_l7959_ec2f6063ae_1, local_t2p_l7960_0512393665_2, local_t2p_l7961_a24b000935_3, local_t2p_l7962_f1a8e34287_4):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14, unit_ac2a4879f67a, unit_b242767a311b, unit_c5fed1039dd5, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_5 as unit_b242767a311b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_b1f7e34d14 = True
    with state._heap.frame(state, (local_t2p_l7958_3080726ecd_0, local_t2p_l7959_ec2f6063ae_1, local_t2p_l7960_0512393665_2, local_t2p_l7961_a24b000935_3, local_t2p_l7962_f1a8e34287_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l7963_0ae29a4b4b_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l7963_0ae29a4b4b_6)
                    value_9 = value_8
                local_t2p_l7964_f905f4f808_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7964_f905f4f808_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l7961_a24b000935_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._read_tag_722c8d56560652(value_11, _roots.operands[-1])
                value_13 = value_12 == 7
                if value_13:
                    value_15 = local_t2p_l7959_ec2f6063ae_1.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = local_t2p_l7961_a24b000935_3.get()
                    _stmt_stack[-1].append(value_16)
                    if value_16.tag != 7:
                        raise PortableFault(1, None)
                    value_17 = value_16._read(0)
                    _stmt_stack[-1].append(value_17)
                    value_18 = local_t2p_l7964_f905f4f808_9
                    if not isinstance(value_15, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_15.check(state._heap, value_17, 1, "t2p: invalid weak-table handle")
                    value_19 = _roots.keep(value_15.entries.get(id(value_17)))
                    if value_19 is None:
                        value_20 = value_18
                    else:
                        value_20 = value_19[1]
                    value_21 = _roots.keep(value_20)
                    value_14 = value_21
                else:
                    value_22 = local_t2p_l7964_f905f4f808_9
                    value_14 = value_22
                local_t2p_l7965_8b1a52d4dc_22 = value_14
                _roots.scopes[-1].append(local_t2p_l7965_8b1a52d4dc_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l7965_8b1a52d4dc_22
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24.get()
                _stmt_stack[-1].append(value_25)
                value_26 = len(value_25.cells)
                value_27 = int(value_26) & ((1 << 64) - 1)
                value_28 = float(value_27)
                value_29 = value_28 == 0.0
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        _roots.operands[0].append(value_31)
                        return value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l7965_8b1a52d4dc_22
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = 0.0
                if math.isnan(value_34):
                    value_34 = 0
                elif math.isinf(value_34):
                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                else:
                    value_34 = int(value_34)
                value_35 = int(value_34) & ((1 << 64) - 1)
                if value_35 < 0 or value_35 >= len(value_33.cells):
                    raise PortableFault(1, None)
                value_36 = value_33.cells[value_35].get()
                local_t2p_l7966_297c01ee3b_36 = value_36
                _roots.scopes[-1].append(local_t2p_l7966_297c01ee3b_36)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_38 = local_t2p_l7966_297c01ee3b_36
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                local_t2p_l7967_9374922dd9_40 = value_40
                _roots.scopes[-1].append(local_t2p_l7967_9374922dd9_40)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l7960_0512393665_2.get()
                value_43 = value_42 == "name"
                if value_43:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l7967_9374922dd9_40
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_b242767a311b.fn_t2p_rt_browser_html_attributes_ts_attrib_aca35efc8b(state, value_45)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_47)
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
                value_49 = local_t2p_l7960_0512393665_2.get()
                value_50 = value_49 == "value"
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l7967_9374922dd9_40
                        if value_51 is None:
                            raise PortableFault(1, None)
                        value_52 = value_51.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        _roots.operands[0].append(value_55)
                        return value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l7960_0512393665_2.get()
                value_57 = value_56 == "localName"
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l7967_9374922dd9_40
                        if value_58 is None:
                            raise PortableFault(1, None)
                        value_59 = value_58.get()
                        _stmt_stack[-1].append(value_59)
                        value_60 = (value_59._fields[0].get() if value_59._addressed & (1 << 0) else value_59._fields[0])
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_61)
                        _stmt_stack[-1].append(value_62)
                        _roots.operands[0].append(value_62)
                        return value_62
                    except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l7960_0512393665_2.get()
                value_64 = value_63 == "namespaceURI"
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l7967_9374922dd9_40
                        if value_65 is None:
                            raise PortableFault(1, None)
                        value_66 = value_65.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                        value_68 = value_67 == ""
                        if value_68:
                            value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_70)
                            value_69 = value_70
                        else:
                            value_71 = local_t2p_l7967_9374922dd9_40
                            if value_71 is None:
                                raise PortableFault(1, None)
                            value_72 = value_71.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = (value_72._fields[2].get() if value_72._addressed & (1 << 2) else value_72._fields[2])
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_69 = value_75
                        _roots.operands[0].append(value_69)
                        return value_69
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l7960_0512393665_2.get()
                value_77 = value_76 == "prefix"
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l7967_9374922dd9_40
                        if value_78 is None:
                            raise PortableFault(1, None)
                        value_79 = value_78.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = (value_79._fields[3].get() if value_79._addressed & (1 << 3) else value_79._fields[3])
                        value_81 = value_80 == ""
                        if value_81:
                            value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                            _stmt_stack[-1].append(value_83)
                            value_82 = value_83
                        else:
                            value_84 = local_t2p_l7967_9374922dd9_40
                            if value_84 is None:
                                raise PortableFault(1, None)
                            value_85 = value_84.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = (value_85._fields[3].get() if value_85._addressed & (1 << 3) else value_85._fields[3])
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_87)
                            _stmt_stack[-1].append(value_88)
                            value_82 = value_88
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
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l7960_0512393665_2.get()
                value_90 = value_89 == "specified"
                if value_90:
                    _stmt_stack.append([])
                    try:
                        value_91 = _Cell(True)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_de618a50001c.fn_t2p_rt_core_ts_jsBoolean_16140____67045d7e29(state, value_91)
                        _stmt_stack[-1].append(value_92)
                        _roots.operands[0].append(value_92)
                        return value_92
                    except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l7966_297c01ee3b_36
                if value_93 is None:
                    raise PortableFault(1, None)
                value_94 = value_93.get()
                value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                value_99 = (value_98._fields[8].get() if value_98._addressed & (1 << 8) else value_98._fields[8])
                local_t2p_l7968_4d52f512f2_99 = value_99
                _roots.scopes[-1].append(local_t2p_l7968_4d52f512f2_99)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7969_c221ac033f_100 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_102 = local_t2p_l7969_c221ac033f_100
                            value_103 = local_t2p_l7968_4d52f512f2_99
                            if value_103 is None:
                                raise PortableFault(1, None)
                            value_104 = value_103.get()
                            value_105 = len(value_104.cells)
                            value_106 = int(value_105) & ((1 << 64) - 1)
                            value_107 = float(value_106)
                            value_108 = value_102 < value_107
                            value_109 = value_108
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_109:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_110 = local_t2p_l7958_3080726ecd_0.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l7968_4d52f512f2_99
                                if value_111 is None:
                                    raise PortableFault(1, None)
                                value_112 = value_111.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l7969_c221ac033f_100
                                value_114 = value_113
                                if math.isnan(value_114):
                                    value_114 = 0
                                elif math.isinf(value_114):
                                    value_114 = ((1 << 64) - 1) if value_114 > 0 else 0
                                else:
                                    value_114 = int(value_114)
                                value_115 = int(value_114) & ((1 << 64) - 1)
                                if value_115 < 0 or value_115 >= len(value_112.cells):
                                    raise PortableFault(1, None)
                                value_116 = value_112.cells[value_115].get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                                _stmt_stack[-1].append(value_117)
                                if not isinstance(value_110, _WeakMap):
                                    raise PortableFault(1, "t2p: invalid weak-table handle")
                                value_110.check(state._heap, value_116, 1, "t2p: invalid weak-table handle")
                                value_118 = _roots.keep(value_110.entries.get(id(value_116)))
                                if value_118 is None:
                                    value_119 = value_117
                                else:
                                    value_120 = _storage._copy_722c8d56560652(value_118[1], False)
                                    _stmt_stack[-1].append(value_120)
                                    value_119 = value_120
                                value_121 = _roots.keep(value_119)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l7961_a24b000935_3.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = _storage._copy_722c8d56560652(value_123, False)
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSameValue_138477____031696cdb8(state, value_122, value_125)
                                if value_126:
                                    try:
                                        value_127 = local_t2p_l7966_297c01ee3b_36
                                        if value_127 is None:
                                            raise PortableFault(1, None)
                                        value_128 = value_127.get()
                                        value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                        if value_129 is None:
                                            raise PortableFault(1, None)
                                        value_130 = value_129.get()
                                        value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                                        value_132 = _storage._copy_722c8d56560652(value_131, False)
                                        _roots.operands[0].append(value_132)
                                        return value_132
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
                                value_133 = local_t2p_l7969_c221ac033f_100
                                value_134 = value_133 + 1.0
                                local_t2p_l7969_c221ac033f_100 = value_134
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
                value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                _stmt_stack[-1].append(value_135)
                _roots.operands[0].append(value_135)
                return value_135
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623 = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623(state, local_t2p_l8007_61ecf75a28_0, local_t2p_l8008_bccbfb1fa6_1) -> None:
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623 = True
    with state._heap.frame(state, (local_t2p_l8007_61ecf75a28_0, local_t2p_l8008_bccbfb1fa6_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Cannot assign to a read-only HTMLCollection index")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
                _stmt_stack[-1].append(value_4)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a = False
def fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a(state, local_t2p_l8030_8496a59b03_0, local_t2p_l8031_2ba4f5fc4f_1, local_t2p_l8032_8c8cc96bd3_2, local_t2p_l8033_80d9422ba5_3, local_t2p_l8034_b6bdbe5743_4, local_t2p_l8035_e3fc8e3d2b_5):
    "Generated function: fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a"
    global _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a, unit_0b24df48531e, unit_466760dbac82, unit_557cc4ea44b0, unit_59335cdda90e, unit_a3d24487e414, unit_ac2a4879f67a, unit_c4871a41a0ae, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a:
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_f as unit_0b24df48531e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_a as unit_466760dbac82
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_6 as unit_59335cdda90e
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266 import types as unit_a3d24487e414
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_1 as unit_c4871a41a0ae
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_html_attributes_ts_t2p_st_8fe7989f4a = True
    with state._heap.frame(state, (local_t2p_l8030_8496a59b03_0, local_t2p_l8031_2ba4f5fc4f_1, local_t2p_l8032_8c8cc96bd3_2, local_t2p_l8033_80d9422ba5_3, local_t2p_l8034_b6bdbe5743_4, local_t2p_l8035_e3fc8e3d2b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8030_8496a59b03_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8034_b6bdbe5743_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomReceiv_a0186c0b36(state, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l8036_e52a0f1d12_12 = value_12
                _roots.scopes[-1].append(local_t2p_l8036_e52a0f1d12_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l8036_e52a0f1d12_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8034_b6bdbe5743_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l8035_e3fc8e3d2b_5.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_15, value_18, value_20)
                local_t2p_l8037_a63d3145ad_21 = value_21
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l8034_b6bdbe5743_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _storage._read_tag_722c8d56560652(value_23, _roots.operands[-1])
                value_25 = value_24 != 7
                if value_25:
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
                value_28 = local_t2p_l8031_2ba4f5fc4f_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l8034_b6bdbe5743_4.get()
                _stmt_stack[-1].append(value_29)
                if value_29.tag != 7:
                    raise PortableFault(1, None)
                value_30 = value_29._read(0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_31)
                if not isinstance(value_28, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_28.check(state._heap, value_30, 1, "t2p: invalid weak-table handle")
                value_32 = _roots.keep(value_28.entries.get(id(value_30)))
                if value_32 is None:
                    value_33 = value_31
                else:
                    value_34 = _storage._copy_722c8d56560652(value_32[1], False)
                    _stmt_stack[-1].append(value_34)
                    value_33 = value_34
                value_35 = _roots.keep(value_33)
                local_t2p_l8038_4a1c1ccfd0_35 = value_35
                _roots.scopes[-1].append(local_t2p_l8038_4a1c1ccfd0_35)
            except (_Return, _Thrown) as _stmt_error:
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
                value_37 = local_t2p_l8038_4a1c1ccfd0_35
                value_38 = _storage._read_tag_722c8d56560652(value_37, _roots.operands[-1])
                value_39 = value_38 != 0
                if value_39:
                    try:
                        value_40 = local_t2p_l8038_4a1c1ccfd0_35
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _roots.operands[0].append(value_41)
                        return value_41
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
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l8036_e52a0f1d12_12
                        value_43 = local_t2p_l8037_a63d3145ad_21
                        value_44 = -(1.0)
                        with _roots.heap.scope_context:
                            try:
                                value_45 = _Vector([], 0)
                                local_t2p_l8039_ddf6ce9f8b_45 = _roots.bind(_Cell(value_45))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l8039_ddf6ce9f8b_45)
                            value_48 = value_47
                        value_49 = _roots.keep(unit_a3d24487e414.Type_t2p_rt_browser_html_attributes_ts_ChildE_14dfaf1ff1(value_42, value_43, value_44, value_48))
                        local_t2p_l8040_0bc78e8a0a_49 = _roots.bind(_Cell(value_49))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l8040_0bc78e8a0a_49)
                    value_52 = value_51
                local_t2p_l8041_b84e7f7368_52 = value_52
                _roots.scopes[-1].append(local_t2p_l8041_b84e7f7368_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l8033_80d9422ba5_3.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _storage._copy_722c8d56560652(value_54, False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8036_e52a0f1d12_12
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8041_b84e7f7368_52
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1):
                    def invoke(argument2):
                        return unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        return value_61(value_63, value_65)
                    return _Function(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853, invoke, clone, state._function_code(unit_c4871a41a0ae.fn_t2p_rt_browser_html_attributes_ts_t2p_st_d8e677e853), (state, capture0, capture1,))
                value_66 = _roots.keep(value_61(value_58, value_60))
                value_67 = value_66
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke(argument0, argument1):
                        return fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_68()
                    return _Function(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623, invoke, clone, state._function_code(fn_t2p_rt_browser_html_attributes_ts_t2p_st_c7f26d9623), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = value_69
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l8041_b84e7f7368_52
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0):
                    def invoke(argument1):
                        return unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6(state, capture0, _Cell(argument1))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _Cell(value_74)
                        return value_73(value_75)
                    return _Function(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6, invoke, clone, state._function_code(unit_0b24df48531e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_5cddd4aec6), (state, capture0,))
                value_76 = _roots.keep(value_73(value_72))
                value_77 = value_76
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l8036_e52a0f1d12_12
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l8041_b84e7f7368_52
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                def value_82(capture0, capture1):
                    def invoke(argument2):
                        return unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture1.get()
                        value_86 = _Cell(value_85)
                        return value_82(value_84, value_86)
                    return _Function(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817, invoke, clone, state._function_code(unit_466760dbac82.fn_t2p_rt_browser_html_attributes_ts_t2p_st_1729488817), (state, capture0, capture1,))
                value_87 = _roots.keep(value_82(value_79, value_81))
                value_88 = value_87
                _stmt_stack[-1].append(value_88)
                def value_89():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_89()
                    return _Function(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7, invoke, clone, state._function_code(unit_59335cdda90e.fn_t2p_rt_browser_html_attributes_ts_t2p_st_26e034c4d7), (state, ))
                value_90 = _roots.keep(value_89())
                value_91 = value_90
                _stmt_stack[-1].append(value_91)
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(16, (value_67, value_70, value_77, value_88, value_91,))
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_56, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_95)
                _stmt_stack[-1].append(value_96)
                local_t2p_l8042_b2a781f472_96 = value_96
                _roots.scopes[-1].append(local_t2p_l8042_b2a781f472_96)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l8041_b84e7f7368_52
                        value_99 = _Cell(value_98)
                        value_100 = _Vector([value_99], 1)
                        local_t2p_l8043_a267261aa7_100 = _roots.bind(_Cell(value_100))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = _roots.keep(local_t2p_l8043_a267261aa7_100)
                    value_103 = value_102
                local_t2p_l8044_2448fe8c62_103 = value_103
                _roots.scopes[-1].append(local_t2p_l8044_2448fe8c62_103)
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l8042_b2a781f472_96
                value_106 = _storage._read_tag_722c8d56560652(value_105, _roots.operands[-1])
                value_107 = value_106 == 7
                if value_107:
                    try:
                        value_108 = None
                        try:
                            value_110 = local_t2p_l8042_b2a781f472_96
                            if value_110.tag != 7:
                                raise PortableFault(1, None)
                            value_111 = value_110._read(0)
                            if value_111 is None:
                                raise PortableFault(1, None)
                            value_112 = value_111.get()
                            value_109 = value_112
                        except PortableFault as value_113:
                            value_108 = value_113
                            value_109 = None
                        if value_108 is not None:
                            raise value_108
                        value_109._cell(10).value = True
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l8042_b2a781f472_96
                        if value_114.tag != 7:
                            raise PortableFault(1, None)
                        value_115 = value_114._read(0)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsIndexedCollection_28249_724c86f9a3(state, value_116)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_118 = local_t2p_l8032_8c8cc96bd3_2.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l8042_b2a781f472_96
                        if value_119.tag != 7:
                            raise PortableFault(1, None)
                        value_120 = value_119._read(0)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l8044_2448fe8c62_103
                        if not isinstance(value_118, _WeakMap):
                            raise PortableFault(1, "t2p: invalid weak-table handle")
                        value_118.check(state._heap, value_120, 1, "t2p: invalid weak-table handle")
                        value_118.set_entry(value_120, value_121)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_122 = local_t2p_l8031_2ba4f5fc4f_1.get()
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l8034_b6bdbe5743_4.get()
                _stmt_stack[-1].append(value_123)
                if value_123.tag != 7:
                    raise PortableFault(1, None)
                value_124 = value_123._read(0)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l8042_b2a781f472_96
                value_126 = _storage._copy_722c8d56560652(value_125, False)
                _stmt_stack[-1].append(value_126)
                if not isinstance(value_122, _WeakMap):
                    raise PortableFault(1, "t2p: invalid weak-table handle")
                value_122.check(state._heap, value_124, 1, "t2p: invalid weak-table handle")
                value_122.set_entry(value_124, value_126)
            except (_Return, _Thrown) as _stmt_error:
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
                value_127 = local_t2p_l8042_b2a781f472_96
                value_128 = _storage._copy_722c8d56560652(value_127, False)
                _roots.operands[0].append(value_128)
                return value_128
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
