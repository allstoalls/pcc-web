# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74 = False
def fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, local_t2p_l5599_52c8b2b5b1_0, local_t2p_l5600_8d77d46f37_1, local_t2p_l5601_0a7e93b556_2, local_t2p_l5602_69bafbb84b_3, local_t2p_l5603_f731619a85_4, local_t2p_l5604_c6f9d2153c_5) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74"
    global _linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74 = True
    with state._heap.frame(state, (local_t2p_l5599_52c8b2b5b1_0, local_t2p_l5600_8d77d46f37_1, local_t2p_l5601_0a7e93b556_2, local_t2p_l5602_69bafbb84b_3, local_t2p_l5603_f731619a85_4, local_t2p_l5604_c6f9d2153c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l5601_0a7e93b556_2.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = len(value_8.cells)
                value_10 = int(value_9) & ((1 << 64) - 1)
                value_11 = float(value_10)
                value_12 = value_11 != 0.0
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l5602_69bafbb84b_3.get()
                    _stmt_stack[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _stmt_stack[-1].append(value_15)
                    value_16 = len(value_15.cells)
                    value_17 = int(value_16) & ((1 << 64) - 1)
                    value_18 = float(value_17)
                    value_19 = value_18 != 0.0
                    value_13 = value_19
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l5599_52c8b2b5b1_0.get()
                        _stmt_stack[-1].append(value_20)
                        if value_20 is None:
                            raise PortableFault(1, None)
                        value_21 = value_20.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = (value_21._fields[0].get() if value_21._addressed & (1 << 0) else value_21._fields[0])
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l5600_8d77d46f37_1.get()
                                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsNull_15899____123f83af2e(state)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l5601_0a7e93b556_2.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l5602_69bafbb84b_3.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l5603_f731619a85_4.get()
                                value_28 = local_t2p_l5604_c6f9d2153c_5.get()
                                value_29 = _roots.keep(unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomChange_720___d3833fa0cd(value_23, "childList", "", value_24, value_25, value_26, value_27, value_28))
                                local_t2p_l5605_b5b9f2ee9f_29 = _roots.bind(_Cell(value_29))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = _roots.keep(local_t2p_l5605_b5b9f2ee9f_29)
                            value_32 = value_31
                        if value_22 is None:
                            raise PortableFault(1, None)
                        value_33 = value_22.invoke(value_32)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef = False
def fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef(state, local_t2p_l5606_b038060257_0, local_t2p_l5607_d7b0874072_1, local_t2p_l5608_d1fc79620a_2) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef"
    global _linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef, unit_bc6bfd611a40, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef = True
    with state._heap.frame(state, (local_t2p_l5606_b038060257_0, local_t2p_l5607_d7b0874072_1, local_t2p_l5608_d1fc79620a_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5606_b038060257_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5607_d7b0874072_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5609_ea6ae5abbb_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5609_ea6ae5abbb_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l5609_ea6ae5abbb_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[4].get() if value_11._addressed & (1 << 4) else value_11._fields[4])
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l5610_5272bb3c2c_14 = value_14
                _roots.scopes[-1].append(local_t2p_l5610_5272bb3c2c_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = None
                try:
                    value_18 = local_t2p_l5609_ea6ae5abbb_8
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l5608_d1fc79620a_2.get()
                if value_16 is not None:
                    raise value_16
                value_17._cell(4).value = value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l5606_b038060257_0.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                value_27 = local_t2p_l5606_b038060257_0.get()
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                value_30 = value_29 + 1.0
                if value_22 is not None:
                    raise value_22
                value_23._cell(5).value = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_31 = None
                try:
                    value_33 = local_t2p_l5606_b038060257_0.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                value_36 = local_t2p_l5606_b038060257_0.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = (value_37._fields[4].get() if value_37._addressed & (1 << 4) else value_37._fields[4])
                value_39 = value_38 + 1.0
                if value_31 is not None:
                    raise value_31
                value_32._cell(4).value = value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l5606_b038060257_0.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l5607_d7b0874072_1.get()
                        value_44 = local_t2p_l5610_5272bb3c2c_14
                        value_45 = _storage._copy_722c8d56560652(value_44, False)
                        _stmt_stack[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = _Vector([], 0)
                                local_t2p_l5611_49a5b0dda6_46 = _roots.bind(_Cell(value_46))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_48 = _roots.keep(local_t2p_l5611_49a5b0dda6_46)
                            value_49 = value_48
                        with _roots.heap.scope_context:
                            try:
                                value_50 = _Vector([], 0)
                                local_t2p_l5612_38795a7568_50 = _roots.bind(_Cell(value_50))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = _roots.keep(local_t2p_l5612_38795a7568_50)
                            value_53 = value_52
                        value_54 = -(1.0)
                        value_55 = -(1.0)
                        value_56 = _roots.keep(unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomChange_720___d3833fa0cd(value_43, "characterData", "", value_45, value_49, value_53, value_54, value_55))
                        local_t2p_l5613_db2f3245c6_56 = _roots.bind(_Cell(value_56))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l5613_db2f3245c6_56)
                    value_59 = value_58
                if value_42 is None:
                    raise PortableFault(1, None)
                value_60 = value_42.invoke(value_59)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1 = False
def fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, local_t2p_l5614_1ccedaedf0_0, local_t2p_l5615_d9112e4db7_1, local_t2p_l5616_4f9132c25b_2, local_t2p_l5617_d3193b93c2_3, local_t2p_l5618_0131a2b505_4) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1"
    global _linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1 = True
    with state._heap.frame(state, (local_t2p_l5614_1ccedaedf0_0, local_t2p_l5615_d9112e4db7_1, local_t2p_l5616_4f9132c25b_2, local_t2p_l5617_d3193b93c2_3, local_t2p_l5618_0131a2b505_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l5614_1ccedaedf0_0.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                value_10 = len(value_9.cells)
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                local_t2p_l5619_50cc625eb5_12 = value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5614_1ccedaedf0_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                _stmt_stack[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5619_50cc625eb5_12
                        value_19 = local_t2p_l5615_d9112e4db7_1.get()
                        value_20 = local_t2p_l5616_4f9132c25b_2.get()
                        value_21 = local_t2p_l5617_d3193b93c2_3.get()
                        value_22 = local_t2p_l5618_0131a2b505_4.get()
                        value_23 = -(1.0)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l5620_24c232bedb_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l5620_24c232bedb_24)
                            value_27 = value_26
                        with _roots.heap.scope_context:
                            try:
                                value_28 = _Vector([], 0)
                                local_t2p_l5621_b8e019cf84_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l5621_b8e019cf84_28)
                            value_31 = value_30
                        value_32 = -(1.0)
                        value_33 = _roots.keep(unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomNode_450____3dc3f0fa36(value_18, value_19, value_20, value_21, value_22, value_23, value_27, 0.0, value_31, value_32))
                        local_t2p_l5622_6bf3148915_33 = _roots.bind(_Cell(value_33))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l5622_6bf3148915_33)
                    value_36 = value_35
                value_37 = value_17.capacity
                try:
                    value_17.cells.append(_Cell(value_36))
                    value_38 = len(value_17.cells)
                    value_17.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                    if value_17.capacity != value_37:
                        value_17.owner = object()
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
            try:
                value_39 = local_t2p_l5619_50cc625eb5_12
                return value_39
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6 = False
def fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, local_t2p_l5623_1f38ab660c_0, local_t2p_l5624_7a0aeb9178_1, local_t2p_l5625_cc305cf861_2) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6 = True
    with state._heap.frame(state, (local_t2p_l5623_1f38ab660c_0, local_t2p_l5624_7a0aeb9178_1, local_t2p_l5625_cc305cf861_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5624_7a0aeb9178_1.get()
                value_5 = value_4 == ""
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l5624_7a0aeb9178_1.get()
                    value_8 = value_7 == "template"
                    value_9 = value_8
                    if value_8:
                        value_10 = local_t2p_l5625_cc305cf861_2.get()
                        value_11 = value_10 == "http://www.w3.org/1999/xhtml"
                        value_9 = value_11
                    value_6 = value_9
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("t2p: this normalized element needs its independent construction protocol")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_12)
                        _stmt_stack[-1].append(value_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = -(1.0)
                        return value_14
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
                value_15 = local_t2p_l5623_1f38ab660c_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5624_7a0aeb9178_1.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5624_7a0aeb9178_1.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5625_cc305cf861_2.get()
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("")
                _stmt_stack[-1].append(value_23)
                value_24 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_16, value_18, value_20, value_22, value_23)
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d = False
def fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d(state, local_t2p_l5626_db58ed4598_0, local_t2p_l5627_49ed5720e7_1, local_t2p_l5628_f155abb008_2, local_t2p_l5629_6e44c21141_3) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_61982c832d = True
    with state._heap.frame(state, (local_t2p_l5626_db58ed4598_0, local_t2p_l5627_49ed5720e7_1, local_t2p_l5628_f155abb008_2, local_t2p_l5629_6e44c21141_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5628_f155abb008_2.get()
                value_6 = value_5 == ""
                value_7 = value_6
                if not value_6:
                    value_8 = local_t2p_l5628_f155abb008_2.get()
                    value_9 = value_8 == "template"
                    value_10 = value_9
                    if value_9:
                        value_11 = local_t2p_l5629_6e44c21141_3.get()
                        value_12 = value_11 == "http://www.w3.org/1999/xhtml"
                        value_10 = value_12
                    value_7 = value_10
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: qualified element needs its independent construction protocol")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_13)
                        _stmt_stack[-1].append(value_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = -(1.0)
                        return value_15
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
                value_16 = local_t2p_l5626_db58ed4598_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5627_49ed5720e7_1.get()
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5628_f155abb008_2.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5629_6e44c21141_3.get()
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("")
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_17, value_19, value_21, value_23, value_24)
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

def fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, local_t2p_l5630_bd61826e85_0, local_t2p_l5631_ae19c9f834_1) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6"
    with state._heap.frame(state, (local_t2p_l5630_bd61826e85_0, local_t2p_l5631_ae19c9f834_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5630_bd61826e85_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("#text")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5631_ae19c9f834_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_4, value_5, value_6, value_7, value_9)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_bd3f7ed155(state, local_t2p_l5632_88882054ac_0) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_bd3f7ed155"
    with state._heap.frame(state, (local_t2p_l5632_88882054ac_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l5632_88882054ac_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("#document-fragment")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("")
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_3, value_4, value_5, value_6, value_7)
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2 = False
def fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2(state, local_t2p_l5633_1f13e19cb7_0, local_t2p_l5634_cf221232a3_1, local_t2p_l5635_1e8a3a584c_2) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_2_bd6fb52ca2 = True
    with state._heap.frame(state, (local_t2p_l5633_1f13e19cb7_0, local_t2p_l5634_cf221232a3_1, local_t2p_l5635_1e8a3a584c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5633_1f13e19cb7_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5634_cf221232a3_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5636_25566396de_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5636_25566396de_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l5636_25566396de_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = value_12 == "#text"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l5636_25566396de_8
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                    value_18 = value_17 == "#comment"
                    value_14 = value_18
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5633_1f13e19cb7_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5634_cf221232a3_1.get()
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l5635_1e8a3a584c_2.get()
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef(state, value_20, value_22, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l5636_25566396de_8
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                value_29 = value_28 == "#document"
                value_30 = value_29
                if not value_29:
                    value_31 = local_t2p_l5636_25566396de_8
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    _stmt_stack[-1].append(value_32)
                    value_33 = (value_32._fields[1].get() if value_32._addressed & (1 << 1) else value_32._fields[1])
                    value_34 = value_33 == "#documentType"
                    value_30 = value_34
                if value_30:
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
                value_35 = local_t2p_l5636_25566396de_8
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                value_38 = value_37 == ""
                value_39 = value_38
                if value_38:
                    value_40 = local_t2p_l5636_25566396de_8
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                    value_43 = value_42 != "#document-fragment"
                    value_39 = value_43
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_44 = _Cell("t2p: this node text replacement is not admitted")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_44)
                        _stmt_stack[-1].append(value_45)
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l5637_643552ab05_45 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_47 = local_t2p_l5637_643552ab05_45
                            value_48 = local_t2p_l5636_25566396de_8
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_50 = (value_49._fields[6].get() if value_49._addressed & (1 << 6) else value_49._fields[6])
                            if value_50 is None:
                                raise PortableFault(1, None)
                            value_51 = value_50.get()
                            value_52 = len(value_51.cells)
                            value_53 = int(value_52) & ((1 << 64) - 1)
                            value_54 = float(value_53)
                            value_55 = value_47 < value_54
                            value_56 = value_55
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_56:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l5633_1f13e19cb7_0.get()
                                _stmt_stack[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = (value_58._fields[7].get() if value_58._addressed & (1 << 7) else value_58._fields[7])
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l5636_25566396de_8
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = (value_61._fields[6].get() if value_61._addressed & (1 << 6) else value_61._fields[6])
                                _stmt_stack[-1].append(value_62)
                                if value_62 is None:
                                    raise PortableFault(1, None)
                                value_63 = value_62.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l5637_643552ab05_45
                                value_65 = value_64
                                if math.isnan(value_65):
                                    value_65 = 0
                                elif math.isinf(value_65):
                                    value_65 = ((1 << 64) - 1) if value_65 > 0 else 0
                                else:
                                    value_65 = int(value_65)
                                value_66 = int(value_65) & ((1 << 64) - 1)
                                if value_66 < 0 or value_66 >= len(value_63.cells):
                                    raise PortableFault(1, None)
                                value_67 = value_63.cells[value_66].get()
                                if value_59 is None:
                                    raise PortableFault(1, None)
                                value_68 = value_59.invoke(value_67)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_69 = None
                                try:
                                    value_71 = local_t2p_l5633_1f13e19cb7_0.get()
                                    if value_71 is None:
                                        raise PortableFault(1, None)
                                    value_72 = value_71.get()
                                    value_70 = value_72
                                except PortableFault as value_73:
                                    value_69 = value_73
                                    value_70 = None
                                value_74 = local_t2p_l5633_1f13e19cb7_0.get()
                                if value_74 is None:
                                    raise PortableFault(1, None)
                                value_75 = value_74.get()
                                value_76 = (value_75._fields[5].get() if value_75._addressed & (1 << 5) else value_75._fields[5])
                                value_77 = value_76 + 1.0
                                if value_69 is not None:
                                    raise value_69
                                value_70._cell(5).value = value_77
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_78 = None
                                try:
                                    value_80 = local_t2p_l5633_1f13e19cb7_0.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l5636_25566396de_8
                                    if value_82 is None:
                                        raise PortableFault(1, None)
                                    value_83 = value_82.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = (value_83._fields[6].get() if value_83._addressed & (1 << 6) else value_83._fields[6])
                                    _stmt_stack[-1].append(value_84)
                                    if value_84 is None:
                                        raise PortableFault(1, None)
                                    value_85 = value_84.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = local_t2p_l5637_643552ab05_45
                                    value_87 = value_86
                                    if math.isnan(value_87):
                                        value_87 = 0
                                    elif math.isinf(value_87):
                                        value_87 = ((1 << 64) - 1) if value_87 > 0 else 0
                                    else:
                                        value_87 = int(value_87)
                                    value_88 = int(value_87) & ((1 << 64) - 1)
                                    if value_88 < 0 or value_88 >= len(value_85.cells):
                                        raise PortableFault(1, None)
                                    value_89 = value_85.cells[value_88].get()
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_81, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    if value_91 is None:
                                        raise PortableFault(1, None)
                                    value_92 = value_91.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_79 = value_92
                                except PortableFault as value_93:
                                    value_78 = value_93
                                    value_79 = None
                                value_94 = -(1.0)
                                if value_78 is not None:
                                    raise value_78
                                value_79._cell(5).value = value_94
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_95 = local_t2p_l5637_643552ab05_45
                                value_96 = value_95 + 1.0
                                local_t2p_l5637_643552ab05_45 = value_96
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
                with _roots.heap.scope_context:
                    try:
                        value_97 = _Vector([], 0)
                        local_t2p_l5638_83ba812c51_97 = _roots.bind(_Cell(value_97))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = _roots.keep(local_t2p_l5638_83ba812c51_97)
                    value_100 = value_99
                local_t2p_l5639_4531cee5cc_100 = value_100
                _roots.scopes[-1].append(local_t2p_l5639_4531cee5cc_100)
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l5635_1e8a3a584c_2.get()
                value_103 = value_102 != ""
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = local_t2p_l5633_1f13e19cb7_0.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l5635_1e8a3a584c_2.get()
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_105, value_107)
                        local_t2p_l5640_2032d5f849_108 = value_108
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_110 = None
                        try:
                            value_112 = local_t2p_l5633_1f13e19cb7_0.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l5640_2032d5f849_108
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_113, value_115)
                            _stmt_stack[-1].append(value_116)
                            if value_116 is None:
                                raise PortableFault(1, None)
                            value_117 = value_116.get()
                            _stmt_stack[-1].append(value_117)
                            value_111 = value_117
                        except PortableFault as value_118:
                            value_110 = value_118
                            value_111 = None
                        value_119 = local_t2p_l5634_cf221232a3_1.get()
                        if value_110 is not None:
                            raise value_110
                        value_111._cell(5).value = value_119
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_120 = local_t2p_l5639_4531cee5cc_100
                        if value_120 is None:
                            raise PortableFault(1, None)
                        value_121 = value_120.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l5640_2032d5f849_108
                        value_123 = value_121.capacity
                        try:
                            value_121.cells.append(_Cell(value_122))
                            value_124 = len(value_121.cells)
                            value_121.capacity = value_123 if value_124 <= value_123 else max(value_124, max(1, value_123 * 2))
                            if value_121.capacity != value_123:
                                value_121.owner = object()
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
            try:
                value_125 = local_t2p_l5636_25566396de_8
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                value_127 = (value_126._fields[6].get() if value_126._addressed & (1 << 6) else value_126._fields[6])
                local_t2p_l5641_1a07891e72_127 = value_127
                _roots.scopes[-1].append(local_t2p_l5641_1a07891e72_127)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_129 = None
                try:
                    value_131 = local_t2p_l5636_25566396de_8
                    if value_131 is None:
                        raise PortableFault(1, None)
                    value_132 = value_131.get()
                    value_130 = value_132
                except PortableFault as value_133:
                    value_129 = value_133
                    value_130 = None
                value_134 = local_t2p_l5639_4531cee5cc_100
                if value_129 is not None:
                    raise value_129
                value_130._cell(6).value = value_134
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_135 = None
                try:
                    value_137 = local_t2p_l5633_1f13e19cb7_0.get()
                    if value_137 is None:
                        raise PortableFault(1, None)
                    value_138 = value_137.get()
                    value_136 = value_138
                except PortableFault as value_139:
                    value_135 = value_139
                    value_136 = None
                value_140 = local_t2p_l5633_1f13e19cb7_0.get()
                if value_140 is None:
                    raise PortableFault(1, None)
                value_141 = value_140.get()
                value_142 = (value_141._fields[5].get() if value_141._addressed & (1 << 5) else value_141._fields[5])
                value_143 = value_142 + 1.0
                if value_135 is not None:
                    raise value_135
                value_136._cell(5).value = value_143
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_144 = None
                try:
                    value_146 = local_t2p_l5633_1f13e19cb7_0.get()
                    if value_146 is None:
                        raise PortableFault(1, None)
                    value_147 = value_146.get()
                    value_145 = value_147
                except PortableFault as value_148:
                    value_144 = value_148
                    value_145 = None
                value_149 = local_t2p_l5633_1f13e19cb7_0.get()
                if value_149 is None:
                    raise PortableFault(1, None)
                value_150 = value_149.get()
                value_151 = (value_150._fields[4].get() if value_150._addressed & (1 << 4) else value_150._fields[4])
                value_152 = value_151 + 1.0
                if value_144 is not None:
                    raise value_144
                value_145._cell(4).value = value_152
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_153 = local_t2p_l5633_1f13e19cb7_0.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = local_t2p_l5634_cf221232a3_1.get()
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l5639_4531cee5cc_100
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = local_t2p_l5641_1a07891e72_127
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = -(1.0)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = -(1.0)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_154, value_156, value_158, value_160, value_162, value_164)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de = False
def fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de(state, local_t2p_l5642_ea8c25e16b_0, local_t2p_l5643_77f4449ff5_1, local_t2p_l5644_67d3088e0f_2) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_307_f2b61346de = True
    with state._heap.frame(state, (local_t2p_l5642_ea8c25e16b_0, local_t2p_l5643_77f4449ff5_1, local_t2p_l5644_67d3088e0f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5642_ea8c25e16b_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5643_77f4449ff5_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5645_717da20079_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5645_717da20079_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l5645_717da20079_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                value_13 = value_12 == "#text"
                value_14 = value_13
                if not value_13:
                    value_15 = local_t2p_l5645_717da20079_8
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                    value_18 = value_17 == "#comment"
                    value_14 = value_18
                if value_14:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5642_ea8c25e16b_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5643_77f4449ff5_1.get()
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l5644_67d3088e0f_2.get()
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = fn_t2p_rt_dom_tree_ts_replaceData_537____e66f46f4ef(state, value_20, value_22, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, local_t2p_l5646_c5da6a2028_0, local_t2p_l5647_d4e8049003_1) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d"
    with state._heap.frame(state, (local_t2p_l5646_c5da6a2028_0, local_t2p_l5647_d4e8049003_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5648_1a3bf7e755_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l5648_1a3bf7e755_2
                            value_5 = local_t2p_l5646_c5da6a2028_0.get()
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
                                value_12 = local_t2p_l5646_c5da6a2028_0.get()
                                _stmt_stack[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = local_t2p_l5648_1a3bf7e755_2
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
                                value_18 = local_t2p_l5647_d4e8049003_1.get()
                                value_19 = value_17 == value_18
                                if value_19:
                                    try:
                                        value_20 = local_t2p_l5648_1a3bf7e755_2
                                        return value_20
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
                                value_21 = local_t2p_l5648_1a3bf7e755_2
                                value_22 = value_21 + 1.0
                                local_t2p_l5648_1a3bf7e755_2 = value_22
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
                value_23 = -(1.0)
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

_linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4 = False
def fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, local_t2p_l5649_c8b5628372_0, local_t2p_l5650_f1c59628fc_1, local_t2p_l5651_629d56bf67_2) -> None:
    "Generated function: fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4"
    global _linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4 = True
    with state._heap.frame(state, (local_t2p_l5649_c8b5628372_0, local_t2p_l5650_f1c59628fc_1, local_t2p_l5651_629d56bf67_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5649_c8b5628372_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5650_f1c59628fc_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5652_7d43ce5351_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5652_7d43ce5351_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l5652_7d43ce5351_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = value_12 < 0.0
                if value_13:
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
                value_14 = local_t2p_l5649_c8b5628372_0.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[7].get() if value_15._addressed & (1 << 7) else value_15._fields[7])
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5650_f1c59628fc_1.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_18 = value_16.invoke(value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l5652_7d43ce5351_8
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[5].get() if value_20._addressed & (1 << 5) else value_20._fields[5])
                value_22 = value_21 < 0.0
                if value_22:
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
                value_23 = local_t2p_l5649_c8b5628372_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5652_7d43ce5351_8
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[5].get() if value_26._addressed & (1 << 5) else value_26._fields[5])
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_24, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l5653_dc5ecb313b_29 = value_29
                _roots.scopes[-1].append(local_t2p_l5653_dc5ecb313b_29)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = _Vector([], 0)
                        local_t2p_l5654_5eb886ea7e_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l5654_5eb886ea7e_31)
                    value_34 = value_33
                local_t2p_l5655_b5e73e330f_34 = value_34
                _roots.scopes[-1].append(local_t2p_l5655_b5e73e330f_34)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l5656_56e1e951be_35 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_37 = local_t2p_l5656_56e1e951be_35
                            value_38 = local_t2p_l5653_dc5ecb313b_29
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = len(value_41.cells)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            value_44 = float(value_43)
                            value_45 = value_37 < value_44
                            value_46 = value_45
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_46:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_47 = local_t2p_l5653_dc5ecb313b_29
                                if value_47 is None:
                                    raise PortableFault(1, None)
                                value_48 = value_47.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = (value_48._fields[6].get() if value_48._addressed & (1 << 6) else value_48._fields[6])
                                _stmt_stack[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = local_t2p_l5656_56e1e951be_35
                                value_52 = value_51
                                if math.isnan(value_52):
                                    value_52 = 0
                                elif math.isinf(value_52):
                                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                else:
                                    value_52 = int(value_52)
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                if value_53 < 0 or value_53 >= len(value_50.cells):
                                    raise PortableFault(1, None)
                                value_54 = value_50.cells[value_53].get()
                                value_55 = local_t2p_l5650_f1c59628fc_1.get()
                                value_56 = value_54 != value_55
                                if value_56:
                                    with _roots.heap.statement_context:
                                        value_57 = local_t2p_l5655_b5e73e330f_34
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l5653_dc5ecb313b_29
                                        if value_59 is None:
                                            raise PortableFault(1, None)
                                        value_60 = value_59.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = (value_60._fields[6].get() if value_60._addressed & (1 << 6) else value_60._fields[6])
                                        _stmt_stack[-1].append(value_61)
                                        if value_61 is None:
                                            raise PortableFault(1, None)
                                        value_62 = value_61.get()
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = local_t2p_l5656_56e1e951be_35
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
                                        value_67 = value_58.capacity
                                        try:
                                            value_58.cells.append(_Cell(value_66))
                                            value_68 = len(value_58.cells)
                                            value_58.capacity = value_67 if value_68 <= value_67 else max(value_68, max(1, value_67 * 2))
                                            if value_58.capacity != value_67:
                                                value_58.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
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
                                value_69 = local_t2p_l5656_56e1e951be_35
                                value_70 = value_69 + 1.0
                                local_t2p_l5656_56e1e951be_35 = value_70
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
                value_71 = local_t2p_l5653_dc5ecb313b_29
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                value_73 = (value_72._fields[6].get() if value_72._addressed & (1 << 6) else value_72._fields[6])
                local_t2p_l5657_e21418544e_73 = value_73
                _roots.scopes[-1].append(local_t2p_l5657_e21418544e_73)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l5657_e21418544e_73
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l5650_f1c59628fc_1.get()
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_76, value_78)
                local_t2p_l5658_62e05a2800_79 = value_79
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = None
                try:
                    value_83 = local_t2p_l5649_c8b5628372_0.get()
                    if value_83 is None:
                        raise PortableFault(1, None)
                    value_84 = value_83.get()
                    value_82 = value_84
                except PortableFault as value_85:
                    value_81 = value_85
                    value_82 = None
                value_86 = local_t2p_l5649_c8b5628372_0.get()
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                value_88 = (value_87._fields[5].get() if value_87._addressed & (1 << 5) else value_87._fields[5])
                value_89 = value_88 + 1.0
                if value_81 is not None:
                    raise value_81
                value_82._cell(5).value = value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_90 = None
                try:
                    value_92 = local_t2p_l5653_dc5ecb313b_29
                    if value_92 is None:
                        raise PortableFault(1, None)
                    value_93 = value_92.get()
                    value_91 = value_93
                except PortableFault as value_94:
                    value_90 = value_94
                    value_91 = None
                value_95 = local_t2p_l5655_b5e73e330f_34
                if value_90 is not None:
                    raise value_90
                value_91._cell(6).value = value_95
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_96 = None
                try:
                    value_98 = local_t2p_l5652_7d43ce5351_8
                    if value_98 is None:
                        raise PortableFault(1, None)
                    value_99 = value_98.get()
                    value_97 = value_99
                except PortableFault as value_100:
                    value_96 = value_100
                    value_97 = None
                value_101 = -(1.0)
                if value_96 is not None:
                    raise value_96
                value_97._cell(5).value = value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l5651_629d56bf67_2.get()
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_103 = local_t2p_l5649_c8b5628372_0.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = local_t2p_l5653_dc5ecb313b_29
                        if value_105 is None:
                            raise PortableFault(1, None)
                        value_106 = value_105.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = (value_106._fields[0].get() if value_106._addressed & (1 << 0) else value_106._fields[0])
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        with _roots.heap.scope_context:
                            try:
                                value_109 = _Vector([], 0)
                                local_t2p_l5659_46da3095fc_109 = _roots.bind(_Cell(value_109))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_111 = _roots.keep(local_t2p_l5659_46da3095fc_109)
                            value_112 = value_111
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        with _roots.heap.scope_context:
                            try:
                                value_114 = local_t2p_l5650_f1c59628fc_1.get()
                                value_115 = _Cell(value_114)
                                value_116 = _Vector([value_115], 1)
                                local_t2p_l5660_6068fb6fec_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l5660_6068fb6fec_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l5658_62e05a2800_79
                        value_122 = value_121 > 0.0
                        if value_122:
                            value_124 = local_t2p_l5657_e21418544e_73
                            if value_124 is None:
                                raise PortableFault(1, None)
                            value_125 = value_124.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l5658_62e05a2800_79
                            value_127 = value_126 - 1.0
                            value_128 = value_127
                            if math.isnan(value_128):
                                value_128 = 0
                            elif math.isinf(value_128):
                                value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                            else:
                                value_128 = int(value_128)
                            value_129 = int(value_128) & ((1 << 64) - 1)
                            if value_129 < 0 or value_129 >= len(value_125.cells):
                                raise PortableFault(1, None)
                            value_130 = value_125.cells[value_129].get()
                            value_123 = value_130
                        else:
                            value_131 = -(1.0)
                            value_123 = value_131
                        value_132 = _Cell(value_123)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l5658_62e05a2800_79
                        value_134 = value_133 + 1.0
                        value_135 = local_t2p_l5657_e21418544e_73
                        if value_135 is None:
                            raise PortableFault(1, None)
                        value_136 = value_135.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = len(value_136.cells)
                        value_138 = int(value_137) & ((1 << 64) - 1)
                        value_139 = float(value_138)
                        value_140 = value_134 < value_139
                        if value_140:
                            value_142 = local_t2p_l5657_e21418544e_73
                            if value_142 is None:
                                raise PortableFault(1, None)
                            value_143 = value_142.get()
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l5658_62e05a2800_79
                            value_145 = value_144 + 1.0
                            value_146 = value_145
                            if math.isnan(value_146):
                                value_146 = 0
                            elif math.isinf(value_146):
                                value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                            else:
                                value_146 = int(value_146)
                            value_147 = int(value_146) & ((1 << 64) - 1)
                            if value_147 < 0 or value_147 >= len(value_143.cells):
                                raise PortableFault(1, None)
                            value_148 = value_143.cells[value_147].get()
                            value_141 = value_148
                        else:
                            value_149 = -(1.0)
                            value_141 = value_149
                        value_150 = _Cell(value_141)
                        _stmt_stack[-1].append(value_150)
                        value_151 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_104, value_108, value_113, value_120, value_132, value_150)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4 = False
def fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4(state, local_t2p_l5661_be7456e688_0, local_t2p_l5662_3aa52737a0_1, local_t2p_l5663_7f71aa1748_2) -> bool:
    "Generated function: fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4"
    global _linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4 = True
    with state._heap.frame(state, (local_t2p_l5661_be7456e688_0, local_t2p_l5662_3aa52737a0_1, local_t2p_l5663_7f71aa1748_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_4 = local_t2p_l5663_7f71aa1748_2.get()
                        value_5 = value_4 >= 0.0
                        value_6 = value_5
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_6:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l5663_7f71aa1748_2.get()
                                value_8 = local_t2p_l5662_3aa52737a0_1.get()
                                value_9 = value_7 == value_8
                                if value_9:
                                    try:
                                        return True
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
                                value_10 = local_t2p_l5661_be7456e688_0.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = local_t2p_l5663_7f71aa1748_2.get()
                                value_13 = _Cell(value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_11, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l5664_2cfa0b4e25_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l5664_2cfa0b4e25_14)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_16 = local_t2p_l5664_2cfa0b4e25_14
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                                value_19 = value_18 >= 0.0
                                if value_19:
                                    try:
                                        value_20 = local_t2p_l5664_2cfa0b4e25_14
                                        if value_20 is None:
                                            raise PortableFault(1, None)
                                        value_21 = value_20.get()
                                        value_22 = (value_21._fields[5].get() if value_21._addressed & (1 << 5) else value_21._fields[5])
                                        local_t2p_l5663_7f71aa1748_2.value = value_22
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    try:
                                        value_23 = -(1.0)
                                        local_t2p_l5665_e62cb91f52_23 = value_23
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        def value_25():
                                            nonlocal local_t2p_l5665_e62cb91f52_23
                                            try:
                                                local_t2p_l5666_cb42dfcded_25 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_27 = local_t2p_l5666_cb42dfcded_25
                                                        value_28 = local_t2p_l5661_be7456e688_0.get()
                                                        if value_28 is None:
                                                            raise PortableFault(1, None)
                                                        value_29 = value_28.get()
                                                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                                        if value_30 is None:
                                                            raise PortableFault(1, None)
                                                        value_31 = value_30.get()
                                                        value_32 = len(value_31.cells)
                                                        value_33 = int(value_32) & ((1 << 64) - 1)
                                                        value_34 = float(value_33)
                                                        value_35 = value_27 < value_34
                                                        value_36 = value_35
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_36:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_37 = local_t2p_l5661_be7456e688_0.get()
                                                            _stmt_stack[-1].append(value_37)
                                                            if value_37 is None:
                                                                raise PortableFault(1, None)
                                                            value_38 = value_37.get()
                                                            _stmt_stack[-1].append(value_38)
                                                            value_39 = (value_38._fields[1].get() if value_38._addressed & (1 << 1) else value_38._fields[1])
                                                            _stmt_stack[-1].append(value_39)
                                                            if value_39 is None:
                                                                raise PortableFault(1, None)
                                                            value_40 = value_39.get()
                                                            _stmt_stack[-1].append(value_40)
                                                            value_41 = local_t2p_l5666_cb42dfcded_25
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
                                                            _stmt_stack[-1].append(value_44)
                                                            if value_44 is None:
                                                                raise PortableFault(1, None)
                                                            value_45 = value_44.get()
                                                            _stmt_stack[-1].append(value_45)
                                                            value_46 = (value_45._fields[9].get() if value_45._addressed & (1 << 9) else value_45._fields[9])
                                                            value_47 = local_t2p_l5663_7f71aa1748_2.get()
                                                            value_48 = value_46 == value_47
                                                            if value_48:
                                                                try:
                                                                    value_49 = local_t2p_l5666_cb42dfcded_25
                                                                    local_t2p_l5665_e62cb91f52_23 = value_49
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
                                                        try:
                                                            value_50 = local_t2p_l5666_cb42dfcded_25
                                                            value_51 = value_50 + 1.0
                                                            local_t2p_l5666_cb42dfcded_25 = value_51
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_25()
                                    try:
                                        value_52 = local_t2p_l5665_e62cb91f52_23
                                        local_t2p_l5663_7f71aa1748_2.value = value_52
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
            try:
                return False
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc = False
def fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc(state, local_t2p_l5667_5c5c2fcba4_0, local_t2p_l5668_c8d1cd721c_1, local_t2p_l5669_c002e1d1ce_2, local_t2p_l5670_8e867cb618_3) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc = True
    with state._heap.frame(state, (local_t2p_l5667_5c5c2fcba4_0, local_t2p_l5668_c8d1cd721c_1, local_t2p_l5669_c002e1d1ce_2, local_t2p_l5670_8e867cb618_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5667_5c5c2fcba4_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5668_c8d1cd721c_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l5671_22bb44e575_9 = value_9
                _roots.scopes[-1].append(local_t2p_l5671_22bb44e575_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l5667_5c5c2fcba4_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5669_c002e1d1ce_2.get()
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l5672_1b00356c6d_15 = value_15
                _roots.scopes[-1].append(local_t2p_l5672_1b00356c6d_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l5671_22bb44e575_9
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                value_20 = value_19 == "#document"
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("t2p: Document child cardinality and adoption need a separate insertion protocol")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_21)
                        _stmt_stack[-1].append(value_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l5671_22bb44e575_9
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _stmt_stack[-1].append(value_24)
                value_25 = (value_24._fields[2].get() if value_24._addressed & (1 << 2) else value_24._fields[2])
                value_26 = value_25 == ""
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l5671_22bb44e575_9
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                    value_31 = value_30 != "#document-fragment"
                    value_27 = value_31
                if value_27:
                    try:
                        return "HierarchyRequestError"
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
                value_32 = local_t2p_l5667_5c5c2fcba4_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5669_c002e1d1ce_2.get()
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5668_c8d1cd721c_1.get()
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_t2p_rt_dom_tree_ts_ancestor_4010____3f581e98b4(state, value_33, value_35, value_37)
                if value_38:
                    try:
                        return "HierarchyRequestError"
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
                value_39 = local_t2p_l5670_8e867cb618_3.get()
                value_40 = value_39 >= 0.0
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l5671_22bb44e575_9
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _stmt_stack[-1].append(value_43)
                    value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l5670_8e867cb618_3.get()
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_45, value_47)
                    value_49 = value_48 < 0.0
                    value_41 = value_49
                if value_41:
                    try:
                        return "NotFoundError"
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
                value_50 = local_t2p_l5672_1b00356c6d_15
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[2].get() if value_51._addressed & (1 << 2) else value_51._fields[2])
                value_53 = value_52 == ""
                value_54 = value_53
                if value_53:
                    value_55 = local_t2p_l5672_1b00356c6d_15
                    if value_55 is None:
                        raise PortableFault(1, None)
                    value_56 = value_55.get()
                    _stmt_stack[-1].append(value_56)
                    value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                    value_58 = value_57 != "#text"
                    value_54 = value_58
                value_59 = value_54
                if value_54:
                    value_60 = local_t2p_l5672_1b00356c6d_15
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                    value_63 = value_62 != "#comment"
                    value_59 = value_63
                value_64 = value_59
                if value_59:
                    value_65 = local_t2p_l5672_1b00356c6d_15
                    if value_65 is None:
                        raise PortableFault(1, None)
                    value_66 = value_65.get()
                    _stmt_stack[-1].append(value_66)
                    value_67 = (value_66._fields[1].get() if value_66._addressed & (1 << 1) else value_66._fields[1])
                    value_68 = value_67 != "#document-fragment"
                    value_64 = value_68
                if value_64:
                    try:
                        return "HierarchyRequestError"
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf = False
def fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf(state, local_t2p_l5673_46023f9209_0, local_t2p_l5674_8bd82050ca_1, local_t2p_l5675_d6d5b89c35_2, local_t2p_l5676_66f1e48e78_3) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_530_a27d407ecf = True
    with state._heap.frame(state, (local_t2p_l5673_46023f9209_0, local_t2p_l5674_8bd82050ca_1, local_t2p_l5675_d6d5b89c35_2, local_t2p_l5676_66f1e48e78_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5673_46023f9209_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5674_8bd82050ca_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5675_d6d5b89c35_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5676_66f1e48e78_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc(state, value_6, value_8, value_10, value_12)
                local_t2p_l5677_08ccc5c121_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l5677_08ccc5c121_13
                value_16 = value_15 != ""
                if value_16:
                    try:
                        value_17 = local_t2p_l5677_08ccc5c121_13
                        return value_17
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
                value_18 = local_t2p_l5673_46023f9209_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5674_8bd82050ca_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l5678_b7938bd5f6_22 = value_22
                _roots.scopes[-1].append(local_t2p_l5678_b7938bd5f6_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l5673_46023f9209_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5675_d6d5b89c35_2.get()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_25, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l5679_d7e1479040_28 = value_28
                _roots.scopes[-1].append(local_t2p_l5679_d7e1479040_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l5676_66f1e48e78_3.get()
                local_t2p_l5680_868d9b0f11_30 = value_30
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l5680_868d9b0f11_30
                value_33 = local_t2p_l5675_d6d5b89c35_2.get()
                value_34 = value_32 == value_33
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l5678_b7938bd5f6_22
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = (value_36._fields[6].get() if value_36._addressed & (1 << 6) else value_36._fields[6])
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l5675_d6d5b89c35_2.get()
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_38, value_40)
                        local_t2p_l5681_124d3cea00_41 = value_41
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l5681_124d3cea00_41
                        value_44 = value_43 + 1.0
                        value_45 = local_t2p_l5678_b7938bd5f6_22
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = (value_46._fields[6].get() if value_46._addressed & (1 << 6) else value_46._fields[6])
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = len(value_48.cells)
                        value_50 = int(value_49) & ((1 << 64) - 1)
                        value_51 = float(value_50)
                        value_52 = value_44 < value_51
                        if value_52:
                            value_54 = local_t2p_l5678_b7938bd5f6_22
                            if value_54 is None:
                                raise PortableFault(1, None)
                            value_55 = value_54.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                            _stmt_stack[-1].append(value_56)
                            if value_56 is None:
                                raise PortableFault(1, None)
                            value_57 = value_56.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l5681_124d3cea00_41
                            value_59 = value_58 + 1.0
                            value_60 = value_59
                            if math.isnan(value_60):
                                value_60 = 0
                            elif math.isinf(value_60):
                                value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                            else:
                                value_60 = int(value_60)
                            value_61 = int(value_60) & ((1 << 64) - 1)
                            if value_61 < 0 or value_61 >= len(value_57.cells):
                                raise PortableFault(1, None)
                            value_62 = value_57.cells[value_61].get()
                            value_53 = value_62
                        else:
                            value_63 = -(1.0)
                            value_53 = value_63
                        local_t2p_l5680_868d9b0f11_30 = value_53
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = _Vector([], 0)
                        local_t2p_l5682_7143edda30_64 = _roots.bind(_Cell(value_64))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l5682_7143edda30_64)
                    value_67 = value_66
                local_t2p_l5683_3c258a8c52_67 = _roots.bind(_Cell(value_67))
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l5679_d7e1479040_28
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _stmt_stack[-1].append(value_70)
                value_71 = (value_70._fields[1].get() if value_70._addressed & (1 << 1) else value_70._fields[1])
                value_72 = value_71 == "#document-fragment"
                if value_72:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l5684_beb70f5571_72 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_74 = local_t2p_l5684_beb70f5571_72
                                    value_75 = local_t2p_l5679_d7e1479040_28
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    value_77 = (value_76._fields[6].get() if value_76._addressed & (1 << 6) else value_76._fields[6])
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    value_79 = len(value_78.cells)
                                    value_80 = int(value_79) & ((1 << 64) - 1)
                                    value_81 = float(value_80)
                                    value_82 = value_74 < value_81
                                    value_83 = value_82
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_83:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_84 = local_t2p_l5683_3c258a8c52_67.get()
                                        _stmt_stack[-1].append(value_84)
                                        if value_84 is None:
                                            raise PortableFault(1, None)
                                        value_85 = value_84.get()
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = local_t2p_l5679_d7e1479040_28
                                        if value_86 is None:
                                            raise PortableFault(1, None)
                                        value_87 = value_86.get()
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = (value_87._fields[6].get() if value_87._addressed & (1 << 6) else value_87._fields[6])
                                        _stmt_stack[-1].append(value_88)
                                        if value_88 is None:
                                            raise PortableFault(1, None)
                                        value_89 = value_88.get()
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l5684_beb70f5571_72
                                        value_91 = value_90
                                        if math.isnan(value_91):
                                            value_91 = 0
                                        elif math.isinf(value_91):
                                            value_91 = ((1 << 64) - 1) if value_91 > 0 else 0
                                        else:
                                            value_91 = int(value_91)
                                        value_92 = int(value_91) & ((1 << 64) - 1)
                                        if value_92 < 0 or value_92 >= len(value_89.cells):
                                            raise PortableFault(1, None)
                                        value_93 = value_89.cells[value_92].get()
                                        value_94 = value_85.capacity
                                        try:
                                            value_85.cells.append(_Cell(value_93))
                                            value_95 = len(value_85.cells)
                                            value_85.capacity = value_94 if value_95 <= value_94 else max(value_95, max(1, value_94 * 2))
                                            if value_85.capacity != value_94:
                                                value_85.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_96 = local_t2p_l5684_beb70f5571_72
                                        value_97 = value_96 + 1.0
                                        local_t2p_l5684_beb70f5571_72 = value_97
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
                else:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l5683_3c258a8c52_67.get()
                        _stmt_stack[-1].append(value_98)
                        if value_98 is None:
                            raise PortableFault(1, None)
                        value_99 = value_98.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l5675_d6d5b89c35_2.get()
                        value_101 = value_99.capacity
                        try:
                            value_99.cells.append(_Cell(value_100))
                            value_102 = len(value_99.cells)
                            value_99.capacity = value_101 if value_102 <= value_101 else max(value_102, max(1, value_101 * 2))
                            if value_99.capacity != value_101:
                                value_99.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l5685_b4f7a9c9e9_102 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_104 = local_t2p_l5685_b4f7a9c9e9_102
                            value_105 = local_t2p_l5683_3c258a8c52_67.get()
                            if value_105 is None:
                                raise PortableFault(1, None)
                            value_106 = value_105.get()
                            value_107 = len(value_106.cells)
                            value_108 = int(value_107) & ((1 << 64) - 1)
                            value_109 = float(value_108)
                            value_110 = value_104 < value_109
                            value_111 = value_110
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_111:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l5673_46023f9209_0.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l5683_3c258a8c52_67.get()
                                _stmt_stack[-1].append(value_114)
                                if value_114 is None:
                                    raise PortableFault(1, None)
                                value_115 = value_114.get()
                                _stmt_stack[-1].append(value_115)
                                value_116 = local_t2p_l5685_b4f7a9c9e9_102
                                value_117 = value_116
                                if math.isnan(value_117):
                                    value_117 = 0
                                elif math.isinf(value_117):
                                    value_117 = ((1 << 64) - 1) if value_117 > 0 else 0
                                else:
                                    value_117 = int(value_117)
                                value_118 = int(value_117) & ((1 << 64) - 1)
                                if value_118 < 0 or value_118 >= len(value_115.cells):
                                    raise PortableFault(1, None)
                                value_119 = value_115.cells[value_118].get()
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = local_t2p_l5679_d7e1479040_28
                                if value_121 is None:
                                    raise PortableFault(1, None)
                                value_122 = value_121.get()
                                _stmt_stack[-1].append(value_122)
                                value_123 = (value_122._fields[1].get() if value_122._addressed & (1 << 1) else value_122._fields[1])
                                value_124 = value_123 != "#document-fragment"
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_113, value_120, value_125)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_127 = local_t2p_l5685_b4f7a9c9e9_102
                                value_128 = value_127 + 1.0
                                local_t2p_l5685_b4f7a9c9e9_102 = value_128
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
                value_129 = local_t2p_l5679_d7e1479040_28
                if value_129 is None:
                    raise PortableFault(1, None)
                value_130 = value_129.get()
                _stmt_stack[-1].append(value_130)
                value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                value_132 = value_131 == "#document-fragment"
                if value_132:
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l5673_46023f9209_0.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l5675_d6d5b89c35_2.get()
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        with _roots.heap.scope_context:
                            try:
                                value_137 = _Vector([], 0)
                                local_t2p_l5686_2766533595_137 = _roots.bind(_Cell(value_137))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_139 = _roots.keep(local_t2p_l5686_2766533595_137)
                            value_140 = value_139
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = local_t2p_l5683_3c258a8c52_67.get()
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = -(1.0)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = -(1.0)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_134, value_136, value_141, value_143, value_145, value_147)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_149 = _Vector([], 0)
                        local_t2p_l5687_fbe5ea67c2_149 = _roots.bind(_Cell(value_149))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_151 = _roots.keep(local_t2p_l5687_fbe5ea67c2_149)
                    value_152 = value_151
                local_t2p_l5688_6015d4ddaa_152 = _roots.bind(_Cell(value_152))
            except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l5689_32cc9d5671_153 = False
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5690_33e043f9d8_154 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_156 = local_t2p_l5690_33e043f9d8_154
                            value_157 = local_t2p_l5678_b7938bd5f6_22
                            if value_157 is None:
                                raise PortableFault(1, None)
                            value_158 = value_157.get()
                            value_159 = (value_158._fields[6].get() if value_158._addressed & (1 << 6) else value_158._fields[6])
                            if value_159 is None:
                                raise PortableFault(1, None)
                            value_160 = value_159.get()
                            value_161 = len(value_160.cells)
                            value_162 = int(value_161) & ((1 << 64) - 1)
                            value_163 = float(value_162)
                            value_164 = value_156 < value_163
                            value_165 = value_164
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_165:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_166 = local_t2p_l5678_b7938bd5f6_22
                                if value_166 is None:
                                    raise PortableFault(1, None)
                                value_167 = value_166.get()
                                _stmt_stack[-1].append(value_167)
                                value_168 = (value_167._fields[6].get() if value_167._addressed & (1 << 6) else value_167._fields[6])
                                _stmt_stack[-1].append(value_168)
                                if value_168 is None:
                                    raise PortableFault(1, None)
                                value_169 = value_168.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = local_t2p_l5690_33e043f9d8_154
                                value_171 = value_170
                                if math.isnan(value_171):
                                    value_171 = 0
                                elif math.isinf(value_171):
                                    value_171 = ((1 << 64) - 1) if value_171 > 0 else 0
                                else:
                                    value_171 = int(value_171)
                                value_172 = int(value_171) & ((1 << 64) - 1)
                                if value_172 < 0 or value_172 >= len(value_169.cells):
                                    raise PortableFault(1, None)
                                value_173 = value_169.cells[value_172].get()
                                value_174 = local_t2p_l5680_868d9b0f11_30
                                value_175 = value_173 == value_174
                                if value_175:
                                    with _roots.heap.statement_context:
                                        def value_176():
                                            nonlocal local_t2p_l5677_08ccc5c121_13, local_t2p_l5680_868d9b0f11_30, local_t2p_l5689_32cc9d5671_153, local_t2p_l5690_33e043f9d8_154
                                            try:
                                                local_t2p_l5691_8c6dc19734_176 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_178 = local_t2p_l5691_8c6dc19734_176
                                                        value_179 = local_t2p_l5683_3c258a8c52_67.get()
                                                        if value_179 is None:
                                                            raise PortableFault(1, None)
                                                        value_180 = value_179.get()
                                                        value_181 = len(value_180.cells)
                                                        value_182 = int(value_181) & ((1 << 64) - 1)
                                                        value_183 = float(value_182)
                                                        value_184 = value_178 < value_183
                                                        value_185 = value_184
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_185:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_186 = local_t2p_l5688_6015d4ddaa_152.get()
                                                            _stmt_stack[-1].append(value_186)
                                                            if value_186 is None:
                                                                raise PortableFault(1, None)
                                                            value_187 = value_186.get()
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = local_t2p_l5683_3c258a8c52_67.get()
                                                            _stmt_stack[-1].append(value_188)
                                                            if value_188 is None:
                                                                raise PortableFault(1, None)
                                                            value_189 = value_188.get()
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = local_t2p_l5691_8c6dc19734_176
                                                            value_191 = value_190
                                                            if math.isnan(value_191):
                                                                value_191 = 0
                                                            elif math.isinf(value_191):
                                                                value_191 = ((1 << 64) - 1) if value_191 > 0 else 0
                                                            else:
                                                                value_191 = int(value_191)
                                                            value_192 = int(value_191) & ((1 << 64) - 1)
                                                            if value_192 < 0 or value_192 >= len(value_189.cells):
                                                                raise PortableFault(1, None)
                                                            value_193 = value_189.cells[value_192].get()
                                                            value_194 = value_187.capacity
                                                            try:
                                                                value_187.cells.append(_Cell(value_193))
                                                                value_195 = len(value_187.cells)
                                                                value_187.capacity = value_194 if value_195 <= value_194 else max(value_195, max(1, value_194 * 2))
                                                                if value_187.capacity != value_194:
                                                                    value_187.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_196 = local_t2p_l5691_8c6dc19734_176
                                                            value_197 = value_196 + 1.0
                                                            local_t2p_l5691_8c6dc19734_176 = value_197
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_176()
                                    try:
                                        local_t2p_l5689_32cc9d5671_153 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                else:
                                    pass
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l5688_6015d4ddaa_152.get()
                                _stmt_stack[-1].append(value_198)
                                if value_198 is None:
                                    raise PortableFault(1, None)
                                value_199 = value_198.get()
                                _stmt_stack[-1].append(value_199)
                                value_200 = local_t2p_l5678_b7938bd5f6_22
                                if value_200 is None:
                                    raise PortableFault(1, None)
                                value_201 = value_200.get()
                                _stmt_stack[-1].append(value_201)
                                value_202 = (value_201._fields[6].get() if value_201._addressed & (1 << 6) else value_201._fields[6])
                                _stmt_stack[-1].append(value_202)
                                if value_202 is None:
                                    raise PortableFault(1, None)
                                value_203 = value_202.get()
                                _stmt_stack[-1].append(value_203)
                                value_204 = local_t2p_l5690_33e043f9d8_154
                                value_205 = value_204
                                if math.isnan(value_205):
                                    value_205 = 0
                                elif math.isinf(value_205):
                                    value_205 = ((1 << 64) - 1) if value_205 > 0 else 0
                                else:
                                    value_205 = int(value_205)
                                value_206 = int(value_205) & ((1 << 64) - 1)
                                if value_206 < 0 or value_206 >= len(value_203.cells):
                                    raise PortableFault(1, None)
                                value_207 = value_203.cells[value_206].get()
                                value_208 = value_199.capacity
                                try:
                                    value_199.cells.append(_Cell(value_207))
                                    value_209 = len(value_199.cells)
                                    value_199.capacity = value_208 if value_209 <= value_208 else max(value_209, max(1, value_208 * 2))
                                    if value_199.capacity != value_208:
                                        value_199.owner = object()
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
                                value_210 = local_t2p_l5690_33e043f9d8_154
                                value_211 = value_210 + 1.0
                                local_t2p_l5690_33e043f9d8_154 = value_211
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
                value_212 = local_t2p_l5689_32cc9d5671_153
                value_213 = not (value_212)
                if value_213:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l5692_1eca995688_213 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_215 = local_t2p_l5692_1eca995688_213
                                    value_216 = local_t2p_l5683_3c258a8c52_67.get()
                                    if value_216 is None:
                                        raise PortableFault(1, None)
                                    value_217 = value_216.get()
                                    value_218 = len(value_217.cells)
                                    value_219 = int(value_218) & ((1 << 64) - 1)
                                    value_220 = float(value_219)
                                    value_221 = value_215 < value_220
                                    value_222 = value_221
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_222:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_223 = local_t2p_l5688_6015d4ddaa_152.get()
                                        _stmt_stack[-1].append(value_223)
                                        if value_223 is None:
                                            raise PortableFault(1, None)
                                        value_224 = value_223.get()
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = local_t2p_l5683_3c258a8c52_67.get()
                                        _stmt_stack[-1].append(value_225)
                                        if value_225 is None:
                                            raise PortableFault(1, None)
                                        value_226 = value_225.get()
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = local_t2p_l5692_1eca995688_213
                                        value_228 = value_227
                                        if math.isnan(value_228):
                                            value_228 = 0
                                        elif math.isinf(value_228):
                                            value_228 = ((1 << 64) - 1) if value_228 > 0 else 0
                                        else:
                                            value_228 = int(value_228)
                                        value_229 = int(value_228) & ((1 << 64) - 1)
                                        if value_229 < 0 or value_229 >= len(value_226.cells):
                                            raise PortableFault(1, None)
                                        value_230 = value_226.cells[value_229].get()
                                        value_231 = value_224.capacity
                                        try:
                                            value_224.cells.append(_Cell(value_230))
                                            value_232 = len(value_224.cells)
                                            value_224.capacity = value_231 if value_232 <= value_231 else max(value_232, max(1, value_231 * 2))
                                            if value_224.capacity != value_231:
                                                value_224.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_233 = local_t2p_l5692_1eca995688_213
                                        value_234 = value_233 + 1.0
                                        local_t2p_l5692_1eca995688_213 = value_234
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
                value_235 = None
                try:
                    value_237 = local_t2p_l5678_b7938bd5f6_22
                    if value_237 is None:
                        raise PortableFault(1, None)
                    value_238 = value_237.get()
                    value_236 = value_238
                except PortableFault as value_239:
                    value_235 = value_239
                    value_236 = None
                value_240 = local_t2p_l5688_6015d4ddaa_152.get()
                if value_235 is not None:
                    raise value_235
                value_236._cell(6).value = value_240
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l5693_1a414fd1ba_240 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_242 = local_t2p_l5693_1a414fd1ba_240
                            value_243 = local_t2p_l5683_3c258a8c52_67.get()
                            if value_243 is None:
                                raise PortableFault(1, None)
                            value_244 = value_243.get()
                            value_245 = len(value_244.cells)
                            value_246 = int(value_245) & ((1 << 64) - 1)
                            value_247 = float(value_246)
                            value_248 = value_242 < value_247
                            value_249 = value_248
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_249:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_250 = None
                                try:
                                    value_252 = local_t2p_l5673_46023f9209_0.get()
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = local_t2p_l5683_3c258a8c52_67.get()
                                    _stmt_stack[-1].append(value_254)
                                    if value_254 is None:
                                        raise PortableFault(1, None)
                                    value_255 = value_254.get()
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = local_t2p_l5693_1a414fd1ba_240
                                    value_257 = value_256
                                    if math.isnan(value_257):
                                        value_257 = 0
                                    elif math.isinf(value_257):
                                        value_257 = ((1 << 64) - 1) if value_257 > 0 else 0
                                    else:
                                        value_257 = int(value_257)
                                    value_258 = int(value_257) & ((1 << 64) - 1)
                                    if value_258 < 0 or value_258 >= len(value_255.cells):
                                        raise PortableFault(1, None)
                                    value_259 = value_255.cells[value_258].get()
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_253, value_260)
                                    _stmt_stack[-1].append(value_261)
                                    if value_261 is None:
                                        raise PortableFault(1, None)
                                    value_262 = value_261.get()
                                    _stmt_stack[-1].append(value_262)
                                    value_251 = value_262
                                except PortableFault as value_263:
                                    value_250 = value_263
                                    value_251 = None
                                value_264 = local_t2p_l5674_8bd82050ca_1.get()
                                if value_250 is not None:
                                    raise value_250
                                value_251._cell(5).value = value_264
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_265 = local_t2p_l5693_1a414fd1ba_240
                                value_266 = value_265 + 1.0
                                local_t2p_l5693_1a414fd1ba_240 = value_266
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
                value_267 = None
                try:
                    value_269 = local_t2p_l5673_46023f9209_0.get()
                    if value_269 is None:
                        raise PortableFault(1, None)
                    value_270 = value_269.get()
                    value_268 = value_270
                except PortableFault as value_271:
                    value_267 = value_271
                    value_268 = None
                value_272 = local_t2p_l5673_46023f9209_0.get()
                if value_272 is None:
                    raise PortableFault(1, None)
                value_273 = value_272.get()
                value_274 = (value_273._fields[5].get() if value_273._addressed & (1 << 5) else value_273._fields[5])
                value_275 = value_274 + 1.0
                if value_267 is not None:
                    raise value_267
                value_268._cell(5).value = value_275
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_276 = None
                try:
                    value_278 = local_t2p_l5673_46023f9209_0.get()
                    if value_278 is None:
                        raise PortableFault(1, None)
                    value_279 = value_278.get()
                    value_277 = value_279
                except PortableFault as value_280:
                    value_276 = value_280
                    value_277 = None
                value_281 = local_t2p_l5673_46023f9209_0.get()
                if value_281 is None:
                    raise PortableFault(1, None)
                value_282 = value_281.get()
                value_283 = (value_282._fields[4].get() if value_282._addressed & (1 << 4) else value_282._fields[4])
                value_284 = value_283 + 1.0
                if value_276 is not None:
                    raise value_276
                value_277._cell(4).value = value_284
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_285 = local_t2p_l5683_3c258a8c52_67.get()
                _stmt_stack[-1].append(value_285)
                if value_285 is None:
                    raise PortableFault(1, None)
                value_286 = value_285.get()
                _stmt_stack[-1].append(value_286)
                value_287 = len(value_286.cells)
                value_288 = int(value_287) & ((1 << 64) - 1)
                value_289 = float(value_288)
                value_290 = value_289 == 0.0
                if value_290:
                    value_292 = -(1.0)
                    value_291 = value_292
                else:
                    value_293 = local_t2p_l5688_6015d4ddaa_152.get()
                    _stmt_stack[-1].append(value_293)
                    value_294 = _Cell(value_293)
                    _stmt_stack[-1].append(value_294)
                    value_295 = local_t2p_l5683_3c258a8c52_67.get()
                    _stmt_stack[-1].append(value_295)
                    if value_295 is None:
                        raise PortableFault(1, None)
                    value_296 = value_295.get()
                    _stmt_stack[-1].append(value_296)
                    value_297 = 0.0
                    if math.isnan(value_297):
                        value_297 = 0
                    elif math.isinf(value_297):
                        value_297 = ((1 << 64) - 1) if value_297 > 0 else 0
                    else:
                        value_297 = int(value_297)
                    value_298 = int(value_297) & ((1 << 64) - 1)
                    if value_298 < 0 or value_298 >= len(value_296.cells):
                        raise PortableFault(1, None)
                    value_299 = value_296.cells[value_298].get()
                    value_300 = _Cell(value_299)
                    _stmt_stack[-1].append(value_300)
                    value_301 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_294, value_300)
                    value_291 = value_301
                local_t2p_l5694_929d392ebe_301 = value_291
            except (_Return, _Thrown) as _stmt_error:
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
                value_303 = local_t2p_l5673_46023f9209_0.get()
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = local_t2p_l5674_8bd82050ca_1.get()
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = local_t2p_l5683_3c258a8c52_67.get()
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                with _roots.heap.scope_context:
                    try:
                        value_309 = _Vector([], 0)
                        local_t2p_l5695_28185f861b_309 = _roots.bind(_Cell(value_309))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_311 = _roots.keep(local_t2p_l5695_28185f861b_309)
                    value_312 = value_311
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = local_t2p_l5694_929d392ebe_301
                value_315 = value_314 > 0.0
                if value_315:
                    value_317 = local_t2p_l5688_6015d4ddaa_152.get()
                    _stmt_stack[-1].append(value_317)
                    if value_317 is None:
                        raise PortableFault(1, None)
                    value_318 = value_317.get()
                    _stmt_stack[-1].append(value_318)
                    value_319 = local_t2p_l5694_929d392ebe_301
                    value_320 = value_319 - 1.0
                    value_321 = value_320
                    if math.isnan(value_321):
                        value_321 = 0
                    elif math.isinf(value_321):
                        value_321 = ((1 << 64) - 1) if value_321 > 0 else 0
                    else:
                        value_321 = int(value_321)
                    value_322 = int(value_321) & ((1 << 64) - 1)
                    if value_322 < 0 or value_322 >= len(value_318.cells):
                        raise PortableFault(1, None)
                    value_323 = value_318.cells[value_322].get()
                    value_316 = value_323
                else:
                    value_324 = -(1.0)
                    value_316 = value_324
                value_325 = _Cell(value_316)
                _stmt_stack[-1].append(value_325)
                value_326 = local_t2p_l5680_868d9b0f11_30
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_304, value_306, value_308, value_313, value_325, value_327)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5 = False
def fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5(state, local_t2p_l5696_25b5074c37_0, local_t2p_l5697_6d2f47382c_1, local_t2p_l5698_d765509f8d_2) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_6811_cb85017ff5 = True
    with state._heap.frame(state, (local_t2p_l5696_25b5074c37_0, local_t2p_l5697_6d2f47382c_1, local_t2p_l5698_d765509f8d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l5696_25b5074c37_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l5697_6d2f47382c_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5699_6496c75c76_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5699_6496c75c76_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l5696_25b5074c37_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5698_d765509f8d_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_11, value_13)
                _stmt_stack[-1].append(value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l5699_6496c75c76_8
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5698_d765509f8d_2.get()
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_18, value_20)
                value_22 = value_21 < 0.0
                if value_22:
                    try:
                        return "NotFoundError"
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
                value_23 = local_t2p_l5696_25b5074c37_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5698_d765509f8d_2.get()
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_24, value_26, value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = None
                try:
                    value_31 = local_t2p_l5696_25b5074c37_0.get()
                    if value_31 is None:
                        raise PortableFault(1, None)
                    value_32 = value_31.get()
                    value_30 = value_32
                except PortableFault as value_33:
                    value_29 = value_33
                    value_30 = None
                value_34 = local_t2p_l5696_25b5074c37_0.get()
                if value_34 is None:
                    raise PortableFault(1, None)
                value_35 = value_34.get()
                value_36 = (value_35._fields[5].get() if value_35._addressed & (1 << 5) else value_35._fields[5])
                value_37 = value_36 + 1.0
                if value_29 is not None:
                    raise value_29
                value_30._cell(5).value = value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_38 = None
                try:
                    value_40 = local_t2p_l5696_25b5074c37_0.get()
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    value_39 = value_41
                except PortableFault as value_42:
                    value_38 = value_42
                    value_39 = None
                value_43 = local_t2p_l5696_25b5074c37_0.get()
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = (value_44._fields[4].get() if value_44._addressed & (1 << 4) else value_44._fields[4])
                value_46 = value_45 + 1.0
                if value_38 is not None:
                    raise value_38
                value_39._cell(4).value = value_46
            finally:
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b = False
def fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b(state, local_t2p_l5700_b4e22f7270_0, local_t2p_l5701_43eb4c84ec_1, local_t2p_l5702_aa96e3c658_2, local_t2p_l5703_0a87af5bfa_3) -> float:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomImportNode_7308__050ba2555b = True
    with state._heap.frame(state, (local_t2p_l5700_b4e22f7270_0, local_t2p_l5701_43eb4c84ec_1, local_t2p_l5702_aa96e3c658_2, local_t2p_l5703_0a87af5bfa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l5702_aa96e3c658_2.get()
                        value_6 = _Cell(value_5)
                        value_7 = _Vector([value_6], 1)
                        local_t2p_l5704_ff0bec69b6_7 = _roots.bind(_Cell(value_7))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = _roots.keep(local_t2p_l5704_ff0bec69b6_7)
                    value_10 = value_9
                local_t2p_l5705_9e113a328d_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = -(1.0)
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l5706_a3cef51d18_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l5706_a3cef51d18_14)
                    value_17 = value_16
                local_t2p_l5707_5952b5e6c6_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = -(1.0)
                local_t2p_l5708_0d2d887909_19 = value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5709_7c36833eb2_20 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_22 = local_t2p_l5709_7c36833eb2_20
                            value_23 = local_t2p_l5705_9e113a328d_10.get()
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            value_25 = len(value_24.cells)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            value_27 = float(value_26)
                            value_28 = value_22 < value_27
                            value_29 = value_28
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_29:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l5701_43eb4c84ec_1.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l5705_9e113a328d_10.get()
                                    _stmt_stack[-1].append(value_32)
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = local_t2p_l5709_7c36833eb2_20
                                    value_35 = value_34
                                    if math.isnan(value_35):
                                        value_35 = 0
                                    elif math.isinf(value_35):
                                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                    else:
                                        value_35 = int(value_35)
                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                    if value_36 < 0 or value_36 >= len(value_33.cells):
                                        raise PortableFault(1, None)
                                    value_37 = value_33.cells[value_36].get()
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_31, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l5710_264ebe51c0_39 = _roots.bind(_Cell(value_39))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_41 = local_t2p_l5710_264ebe51c0_39.get()
                                    _stmt_stack[-1].append(value_41)
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                    value_44 = value_43 == "#document"
                                    value_45 = value_44
                                    if not value_44:
                                        value_46 = local_t2p_l5710_264ebe51c0_39.get()
                                        _stmt_stack[-1].append(value_46)
                                        if value_46 is None:
                                            raise PortableFault(1, None)
                                        value_47 = value_46.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                        value_49 = value_48 == "#documentType"
                                        value_45 = value_49
                                    value_50 = value_45
                                    if not value_45:
                                        value_51 = local_t2p_l5710_264ebe51c0_39.get()
                                        _stmt_stack[-1].append(value_51)
                                        if value_51 is None:
                                            raise PortableFault(1, None)
                                        value_52 = value_51.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = (value_52._fields[9].get() if value_52._addressed & (1 << 9) else value_52._fields[9])
                                        value_54 = value_53 >= 0.0
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l5708_0d2d887909_19, local_t2p_l5709_7c36833eb2_20
                                            _stmt_stack.append([])
                                            try:
                                                value_56 = _Cell("t2p: importNode needs a selected document type or template owner")
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_56)
                                                _stmt_stack[-1].append(value_57)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                value_58 = -(1.0)
                                                return (value_58,)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        _forwarded = value_55()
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
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l5700_b4e22f7270_0.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l5710_264ebe51c0_39.get()
                                    _stmt_stack[-1].append(value_61)
                                    if value_61 is None:
                                        raise PortableFault(1, None)
                                    value_62 = value_61.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l5710_264ebe51c0_39.get()
                                    _stmt_stack[-1].append(value_65)
                                    if value_65 is None:
                                        raise PortableFault(1, None)
                                    value_66 = value_65.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l5710_264ebe51c0_39.get()
                                    _stmt_stack[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l5710_264ebe51c0_39.get()
                                    _stmt_stack[-1].append(value_73)
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = (value_74._fields[4].get() if value_74._addressed & (1 << 4) else value_74._fields[4])
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = fn_t2p_rt_dom_tree_ts_create_819____1b58b0c3c1(state, value_60, value_64, value_68, value_72, value_76)
                                    local_t2p_l5711_aabfa5fbd2_77 = value_77
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_79 = local_t2p_l5700_b4e22f7270_0.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l5711_aabfa5fbd2_77
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_80, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    local_t2p_l5712_514c91c256_83 = _roots.bind(_Cell(value_83))
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_85 = local_t2p_l5709_7c36833eb2_20
                                    value_86 = value_85 == 0.0
                                    if value_86:
                                        def value_87():
                                            nonlocal local_t2p_l5708_0d2d887909_19, local_t2p_l5709_7c36833eb2_20, local_t2p_l5711_aabfa5fbd2_77
                                            try:
                                                value_88 = local_t2p_l5711_aabfa5fbd2_77
                                                local_t2p_l5708_0d2d887909_19 = value_88
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_87()
                                    else:
                                        def value_89():
                                            nonlocal local_t2p_l5708_0d2d887909_19, local_t2p_l5709_7c36833eb2_20, local_t2p_l5711_aabfa5fbd2_77
                                            try:
                                                value_90 = None
                                                try:
                                                    value_92 = local_t2p_l5712_514c91c256_83.get()
                                                    if value_92 is None:
                                                        raise PortableFault(1, None)
                                                    value_93 = value_92.get()
                                                    value_91 = value_93
                                                except PortableFault as value_94:
                                                    value_90 = value_94
                                                    value_91 = None
                                                value_95 = local_t2p_l5707_5952b5e6c6_17.get()
                                                if value_95 is None:
                                                    raise PortableFault(1, None)
                                                value_96 = value_95.get()
                                                value_97 = local_t2p_l5709_7c36833eb2_20
                                                value_98 = value_97
                                                if math.isnan(value_98):
                                                    value_98 = 0
                                                elif math.isinf(value_98):
                                                    value_98 = ((1 << 64) - 1) if value_98 > 0 else 0
                                                else:
                                                    value_98 = int(value_98)
                                                value_99 = int(value_98) & ((1 << 64) - 1)
                                                if value_99 < 0 or value_99 >= len(value_96.cells):
                                                    raise PortableFault(1, None)
                                                value_100 = value_96.cells[value_99].get()
                                                if value_90 is not None:
                                                    raise value_90
                                                value_91._cell(5).value = value_100
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                value_101 = local_t2p_l5700_b4e22f7270_0.get()
                                                _stmt_stack[-1].append(value_101)
                                                value_102 = _Cell(value_101)
                                                _stmt_stack[-1].append(value_102)
                                                value_103 = local_t2p_l5707_5952b5e6c6_17.get()
                                                _stmt_stack[-1].append(value_103)
                                                if value_103 is None:
                                                    raise PortableFault(1, None)
                                                value_104 = value_103.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = local_t2p_l5709_7c36833eb2_20
                                                value_106 = value_105
                                                if math.isnan(value_106):
                                                    value_106 = 0
                                                elif math.isinf(value_106):
                                                    value_106 = ((1 << 64) - 1) if value_106 > 0 else 0
                                                else:
                                                    value_106 = int(value_106)
                                                value_107 = int(value_106) & ((1 << 64) - 1)
                                                if value_107 < 0 or value_107 >= len(value_104.cells):
                                                    raise PortableFault(1, None)
                                                value_108 = value_104.cells[value_107].get()
                                                value_109 = _Cell(value_108)
                                                _stmt_stack[-1].append(value_109)
                                                value_110 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_102, value_109)
                                                _stmt_stack[-1].append(value_110)
                                                if value_110 is None:
                                                    raise PortableFault(1, None)
                                                value_111 = value_110.get()
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = (value_111._fields[6].get() if value_111._addressed & (1 << 6) else value_111._fields[6])
                                                _stmt_stack[-1].append(value_112)
                                                if value_112 is None:
                                                    raise PortableFault(1, None)
                                                value_113 = value_112.get()
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = local_t2p_l5711_aabfa5fbd2_77
                                                value_115 = value_113.capacity
                                                try:
                                                    value_113.cells.append(_Cell(value_114))
                                                    value_116 = len(value_113.cells)
                                                    value_113.capacity = value_115 if value_116 <= value_115 else max(value_116, max(1, value_115 * 2))
                                                    if value_113.capacity != value_115:
                                                        value_113.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_89()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l5713_ae3dfc2928_116 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_118 = local_t2p_l5713_ae3dfc2928_116
                                                value_119 = local_t2p_l5710_264ebe51c0_39.get()
                                                if value_119 is None:
                                                    raise PortableFault(1, None)
                                                value_120 = value_119.get()
                                                value_121 = (value_120._fields[8].get() if value_120._addressed & (1 << 8) else value_120._fields[8])
                                                if value_121 is None:
                                                    raise PortableFault(1, None)
                                                value_122 = value_121.get()
                                                value_123 = len(value_122.cells)
                                                value_124 = int(value_123) & ((1 << 64) - 1)
                                                value_125 = float(value_124)
                                                value_126 = value_118 < value_125
                                                value_127 = value_126
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_127:
                                                break
                                            try:
                                                def value_128():
                                                    nonlocal local_t2p_l5708_0d2d887909_19, local_t2p_l5709_7c36833eb2_20, local_t2p_l5711_aabfa5fbd2_77, local_t2p_l5713_ae3dfc2928_116
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_129 = local_t2p_l5710_264ebe51c0_39.get()
                                                            if value_129 is None:
                                                                raise PortableFault(1, None)
                                                            value_130 = value_129.get()
                                                            value_131 = (value_130._fields[8].get() if value_130._addressed & (1 << 8) else value_130._fields[8])
                                                            if value_131 is None:
                                                                raise PortableFault(1, None)
                                                            value_132 = value_131.get()
                                                            value_133 = local_t2p_l5713_ae3dfc2928_116
                                                            value_134 = value_133
                                                            if math.isnan(value_134):
                                                                value_134 = 0
                                                            elif math.isinf(value_134):
                                                                value_134 = ((1 << 64) - 1) if value_134 > 0 else 0
                                                            else:
                                                                value_134 = int(value_134)
                                                            value_135 = int(value_134) & ((1 << 64) - 1)
                                                            if value_135 < 0 or value_135 >= len(value_132.cells):
                                                                raise PortableFault(1, None)
                                                            value_136 = value_132.cells[value_135].get()
                                                            local_t2p_l5714_ab25d09066_136 = value_136
                                                            _roots.scopes[-1].append(local_t2p_l5714_ab25d09066_136)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_138 = local_t2p_l5712_514c91c256_83.get()
                                                            _stmt_stack[-1].append(value_138)
                                                            if value_138 is None:
                                                                raise PortableFault(1, None)
                                                            value_139 = value_138.get()
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = (value_139._fields[8].get() if value_139._addressed & (1 << 8) else value_139._fields[8])
                                                            _stmt_stack[-1].append(value_140)
                                                            if value_140 is None:
                                                                raise PortableFault(1, None)
                                                            value_141 = value_140.get()
                                                            _stmt_stack[-1].append(value_141)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_142 = local_t2p_l5714_ab25d09066_136
                                                                    if value_142 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_143 = value_142.get()
                                                                    value_144 = (value_143._fields[0].get() if value_143._addressed & (1 << 0) else value_143._fields[0])
                                                                    value_145 = local_t2p_l5714_ab25d09066_136
                                                                    if value_145 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_146 = value_145.get()
                                                                    value_147 = (value_146._fields[1].get() if value_146._addressed & (1 << 1) else value_146._fields[1])
                                                                    value_148 = local_t2p_l5714_ab25d09066_136
                                                                    if value_148 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_149 = value_148.get()
                                                                    value_150 = (value_149._fields[2].get() if value_149._addressed & (1 << 2) else value_149._fields[2])
                                                                    value_151 = local_t2p_l5714_ab25d09066_136
                                                                    if value_151 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_152 = value_151.get()
                                                                    value_153 = (value_152._fields[3].get() if value_152._addressed & (1 << 3) else value_152._fields[3])
                                                                    value_154 = unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_144, value_147, value_150, value_153, 0.0)
                                                                    local_t2p_l5715_6357fedf31_154 = _roots.bind(_Cell(value_154))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_156 = _roots.keep(local_t2p_l5715_6357fedf31_154)
                                                                value_157 = value_156
                                                            value_158 = value_141.capacity
                                                            try:
                                                                value_141.cells.append(_Cell(value_157))
                                                                value_159 = len(value_141.cells)
                                                                value_141.capacity = value_158 if value_159 <= value_158 else max(value_159, max(1, value_158 * 2))
                                                                if value_141.capacity != value_158:
                                                                    value_141.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_128()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_160():
                                                    nonlocal local_t2p_l5708_0d2d887909_19, local_t2p_l5709_7c36833eb2_20, local_t2p_l5711_aabfa5fbd2_77, local_t2p_l5713_ae3dfc2928_116
                                                    try:
                                                        value_161 = local_t2p_l5713_ae3dfc2928_116
                                                        value_162 = value_161 + 1.0
                                                        local_t2p_l5713_ae3dfc2928_116 = value_162
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_160()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_163 = local_t2p_l5703_0a87af5bfa_3.get()
                                    if value_163:
                                        def value_164():
                                            nonlocal local_t2p_l5708_0d2d887909_19, local_t2p_l5709_7c36833eb2_20, local_t2p_l5711_aabfa5fbd2_77
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l5716_d6ddb3ae01_164 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_166 = local_t2p_l5716_d6ddb3ae01_164
                                                            value_167 = local_t2p_l5710_264ebe51c0_39.get()
                                                            if value_167 is None:
                                                                raise PortableFault(1, None)
                                                            value_168 = value_167.get()
                                                            value_169 = (value_168._fields[6].get() if value_168._addressed & (1 << 6) else value_168._fields[6])
                                                            if value_169 is None:
                                                                raise PortableFault(1, None)
                                                            value_170 = value_169.get()
                                                            value_171 = len(value_170.cells)
                                                            value_172 = int(value_171) & ((1 << 64) - 1)
                                                            value_173 = float(value_172)
                                                            value_174 = value_166 < value_173
                                                            value_175 = value_174
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_175:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_176 = local_t2p_l5705_9e113a328d_10.get()
                                                                _stmt_stack[-1].append(value_176)
                                                                if value_176 is None:
                                                                    raise PortableFault(1, None)
                                                                value_177 = value_176.get()
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = local_t2p_l5710_264ebe51c0_39.get()
                                                                _stmt_stack[-1].append(value_178)
                                                                if value_178 is None:
                                                                    raise PortableFault(1, None)
                                                                value_179 = value_178.get()
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = (value_179._fields[6].get() if value_179._addressed & (1 << 6) else value_179._fields[6])
                                                                _stmt_stack[-1].append(value_180)
                                                                if value_180 is None:
                                                                    raise PortableFault(1, None)
                                                                value_181 = value_180.get()
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = local_t2p_l5716_d6ddb3ae01_164
                                                                value_183 = value_182
                                                                if math.isnan(value_183):
                                                                    value_183 = 0
                                                                elif math.isinf(value_183):
                                                                    value_183 = ((1 << 64) - 1) if value_183 > 0 else 0
                                                                else:
                                                                    value_183 = int(value_183)
                                                                value_184 = int(value_183) & ((1 << 64) - 1)
                                                                if value_184 < 0 or value_184 >= len(value_181.cells):
                                                                    raise PortableFault(1, None)
                                                                value_185 = value_181.cells[value_184].get()
                                                                value_186 = value_177.capacity
                                                                try:
                                                                    value_177.cells.append(_Cell(value_185))
                                                                    value_187 = len(value_177.cells)
                                                                    value_177.capacity = value_186 if value_187 <= value_186 else max(value_187, max(1, value_186 * 2))
                                                                    if value_177.capacity != value_186:
                                                                        value_177.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                            with _roots.heap.statement_context:
                                                                value_188 = local_t2p_l5707_5952b5e6c6_17.get()
                                                                _stmt_stack[-1].append(value_188)
                                                                if value_188 is None:
                                                                    raise PortableFault(1, None)
                                                                value_189 = value_188.get()
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = local_t2p_l5711_aabfa5fbd2_77
                                                                value_191 = value_189.capacity
                                                                try:
                                                                    value_189.cells.append(_Cell(value_190))
                                                                    value_192 = len(value_189.cells)
                                                                    value_189.capacity = value_191 if value_192 <= value_191 else max(value_192, max(1, value_191 * 2))
                                                                    if value_189.capacity != value_191:
                                                                        value_189.owner = object()
                                                                except (MemoryError, OverflowError):
                                                                    raise PortableFault(1, None)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_193 = local_t2p_l5716_d6ddb3ae01_164
                                                                value_194 = value_193 + 1.0
                                                                local_t2p_l5716_d6ddb3ae01_164 = value_194
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                        value_164()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_195 = local_t2p_l5709_7c36833eb2_20
                                value_196 = value_195 + 1.0
                                local_t2p_l5709_7c36833eb2_20 = value_196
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
                value_197 = local_t2p_l5708_0d2d887909_19
                return value_197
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

_linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5 = False
def fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5(state, local_t2p_l5717_64dff0aa67_0, local_t2p_l5718_3ad996c2d8_1, local_t2p_l5719_fb59bc1b55_2, local_t2p_l5720_0efffc9e60_3) -> str:
    "Generated function: fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5"
    global _linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_dom_tree_ts_jsDomReplaceChild_841_3e73a165d5 = True
    with state._heap.frame(state, (local_t2p_l5717_64dff0aa67_0, local_t2p_l5718_3ad996c2d8_1, local_t2p_l5719_fb59bc1b55_2, local_t2p_l5720_0efffc9e60_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5717_64dff0aa67_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5718_3ad996c2d8_1.get()
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5719_fb59bc1b55_2.get()
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5720_0efffc9e60_3.get()
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_rt_dom_tree_ts_jsDomCheckInsertion_4_e6fcc60adc(state, value_6, value_8, value_10, value_12)
                local_t2p_l5721_a47ff63655_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l5721_a47ff63655_13
                value_16 = value_15 != ""
                if value_16:
                    try:
                        value_17 = local_t2p_l5721_a47ff63655_13
                        return value_17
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
                value_18 = local_t2p_l5717_64dff0aa67_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5718_3ad996c2d8_1.get()
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l5722_67c79b6fcf_22 = value_22
                _roots.scopes[-1].append(local_t2p_l5722_67c79b6fcf_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l5717_64dff0aa67_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5719_fb59bc1b55_2.get()
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_25, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l5723_15b036640d_28 = value_28
                _roots.scopes[-1].append(local_t2p_l5723_15b036640d_28)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = _Vector([], 0)
                        local_t2p_l5724_40f57f0e77_30 = _roots.bind(_Cell(value_30))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l5724_40f57f0e77_30)
                    value_33 = value_32
                local_t2p_l5725_44426f688c_33 = _roots.bind(_Cell(value_33))
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l5723_15b036640d_28
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _stmt_stack[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                value_38 = value_37 == "#document-fragment"
                if value_38:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l5726_ca97b8c932_38 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_40 = local_t2p_l5726_ca97b8c932_38
                                    value_41 = local_t2p_l5723_15b036640d_28
                                    if value_41 is None:
                                        raise PortableFault(1, None)
                                    value_42 = value_41.get()
                                    value_43 = (value_42._fields[6].get() if value_42._addressed & (1 << 6) else value_42._fields[6])
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_45 = len(value_44.cells)
                                    value_46 = int(value_45) & ((1 << 64) - 1)
                                    value_47 = float(value_46)
                                    value_48 = value_40 < value_47
                                    value_49 = value_48
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_49:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l5725_44426f688c_33.get()
                                        _stmt_stack[-1].append(value_50)
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l5723_15b036640d_28
                                        if value_52 is None:
                                            raise PortableFault(1, None)
                                        value_53 = value_52.get()
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = (value_53._fields[6].get() if value_53._addressed & (1 << 6) else value_53._fields[6])
                                        _stmt_stack[-1].append(value_54)
                                        if value_54 is None:
                                            raise PortableFault(1, None)
                                        value_55 = value_54.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l5726_ca97b8c932_38
                                        value_57 = value_56
                                        if math.isnan(value_57):
                                            value_57 = 0
                                        elif math.isinf(value_57):
                                            value_57 = ((1 << 64) - 1) if value_57 > 0 else 0
                                        else:
                                            value_57 = int(value_57)
                                        value_58 = int(value_57) & ((1 << 64) - 1)
                                        if value_58 < 0 or value_58 >= len(value_55.cells):
                                            raise PortableFault(1, None)
                                        value_59 = value_55.cells[value_58].get()
                                        value_60 = value_51.capacity
                                        try:
                                            value_51.cells.append(_Cell(value_59))
                                            value_61 = len(value_51.cells)
                                            value_51.capacity = value_60 if value_61 <= value_60 else max(value_61, max(1, value_60 * 2))
                                            if value_51.capacity != value_60:
                                                value_51.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_62 = local_t2p_l5726_ca97b8c932_38
                                        value_63 = value_62 + 1.0
                                        local_t2p_l5726_ca97b8c932_38 = value_63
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
                        try:
                            local_t2p_l5727_cc588257fc_63 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_65 = local_t2p_l5727_cc588257fc_63
                                    value_66 = local_t2p_l5725_44426f688c_33.get()
                                    if value_66 is None:
                                        raise PortableFault(1, None)
                                    value_67 = value_66.get()
                                    value_68 = len(value_67.cells)
                                    value_69 = int(value_68) & ((1 << 64) - 1)
                                    value_70 = float(value_69)
                                    value_71 = value_65 < value_70
                                    value_72 = value_71
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_72:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_73 = local_t2p_l5717_64dff0aa67_0.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l5725_44426f688c_33.get()
                                        _stmt_stack[-1].append(value_75)
                                        if value_75 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_75.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = local_t2p_l5727_cc588257fc_63
                                        value_78 = value_77
                                        if math.isnan(value_78):
                                            value_78 = 0
                                        elif math.isinf(value_78):
                                            value_78 = ((1 << 64) - 1) if value_78 > 0 else 0
                                        else:
                                            value_78 = int(value_78)
                                        value_79 = int(value_78) & ((1 << 64) - 1)
                                        if value_79 < 0 or value_79 >= len(value_76.cells):
                                            raise PortableFault(1, None)
                                        value_80 = value_76.cells[value_79].get()
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(False)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_74, value_81, value_82)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_84 = local_t2p_l5727_cc588257fc_63
                                        value_85 = value_84 + 1.0
                                        local_t2p_l5727_cc588257fc_63 = value_85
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
                        value_86 = local_t2p_l5717_64dff0aa67_0.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l5719_fb59bc1b55_2.get()
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        with _roots.heap.scope_context:
                            try:
                                value_90 = _Vector([], 0)
                                local_t2p_l5728_62d787f6c5_90 = _roots.bind(_Cell(value_90))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_92 = _roots.keep(local_t2p_l5728_62d787f6c5_90)
                            value_93 = value_92
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l5725_44426f688c_33.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = -(1.0)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = -(1.0)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_87, value_89, value_94, value_96, value_98, value_100)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_102 = local_t2p_l5719_fb59bc1b55_2.get()
                        value_103 = local_t2p_l5720_0efffc9e60_3.get()
                        value_104 = value_102 != value_103
                        if value_104:
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l5717_64dff0aa67_0.get()
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l5719_fb59bc1b55_2.get()
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(True)
                                _stmt_stack[-1].append(value_109)
                                value_110 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_106, value_108, value_109)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_111 = local_t2p_l5725_44426f688c_33.get()
                        _stmt_stack[-1].append(value_111)
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l5719_fb59bc1b55_2.get()
                        value_114 = value_112.capacity
                        try:
                            value_112.cells.append(_Cell(value_113))
                            value_115 = len(value_112.cells)
                            value_112.capacity = value_114 if value_115 <= value_114 else max(value_115, max(1, value_114 * 2))
                            if value_112.capacity != value_114:
                                value_112.owner = object()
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l5722_67c79b6fcf_22
                if value_116 is None:
                    raise PortableFault(1, None)
                value_117 = value_116.get()
                value_118 = (value_117._fields[6].get() if value_117._addressed & (1 << 6) else value_117._fields[6])
                local_t2p_l5729_dc0f5e1ce0_118 = value_118
                _roots.scopes[-1].append(local_t2p_l5729_dc0f5e1ce0_118)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l5729_dc0f5e1ce0_118
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = local_t2p_l5720_0efffc9e60_3.get()
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = fn_t2p_rt_dom_tree_ts_position_3282____6250b8ea6d(state, value_121, value_123)
                local_t2p_l5730_171a148829_124 = value_124
            except (_Return, _Thrown) as _stmt_error:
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
                value_126 = local_t2p_l5730_171a148829_124
                value_127 = value_126 < 0.0
                if value_127:
                    try:
                        return "NotFoundError"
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
                value_128 = local_t2p_l5730_171a148829_124
                value_129 = value_128 > 0.0
                if value_129:
                    value_131 = local_t2p_l5729_dc0f5e1ce0_118
                    if value_131 is None:
                        raise PortableFault(1, None)
                    value_132 = value_131.get()
                    _stmt_stack[-1].append(value_132)
                    value_133 = local_t2p_l5730_171a148829_124
                    value_134 = value_133 - 1.0
                    value_135 = value_134
                    if math.isnan(value_135):
                        value_135 = 0
                    elif math.isinf(value_135):
                        value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                    else:
                        value_135 = int(value_135)
                    value_136 = int(value_135) & ((1 << 64) - 1)
                    if value_136 < 0 or value_136 >= len(value_132.cells):
                        raise PortableFault(1, None)
                    value_137 = value_132.cells[value_136].get()
                    value_130 = value_137
                else:
                    value_138 = -(1.0)
                    value_130 = value_138
                local_t2p_l5731_1e5275a3ff_138 = value_130
            except (_Return, _Thrown) as _stmt_error:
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
                value_140 = local_t2p_l5730_171a148829_124
                value_141 = value_140 + 1.0
                value_142 = local_t2p_l5729_dc0f5e1ce0_118
                if value_142 is None:
                    raise PortableFault(1, None)
                value_143 = value_142.get()
                _stmt_stack[-1].append(value_143)
                value_144 = len(value_143.cells)
                value_145 = int(value_144) & ((1 << 64) - 1)
                value_146 = float(value_145)
                value_147 = value_141 < value_146
                if value_147:
                    value_149 = local_t2p_l5729_dc0f5e1ce0_118
                    if value_149 is None:
                        raise PortableFault(1, None)
                    value_150 = value_149.get()
                    _stmt_stack[-1].append(value_150)
                    value_151 = local_t2p_l5730_171a148829_124
                    value_152 = value_151 + 1.0
                    value_153 = value_152
                    if math.isnan(value_153):
                        value_153 = 0
                    elif math.isinf(value_153):
                        value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                    else:
                        value_153 = int(value_153)
                    value_154 = int(value_153) & ((1 << 64) - 1)
                    if value_154 < 0 or value_154 >= len(value_150.cells):
                        raise PortableFault(1, None)
                    value_155 = value_150.cells[value_154].get()
                    value_148 = value_155
                else:
                    value_156 = -(1.0)
                    value_148 = value_156
                local_t2p_l5732_ecdcf36550_156 = value_148
            except (_Return, _Thrown) as _stmt_error:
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
                value_158 = local_t2p_l5717_64dff0aa67_0.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l5720_0efffc9e60_3.get()
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(False)
                _stmt_stack[-1].append(value_162)
                value_163 = fn_t2p_rt_dom_tree_ts_detach_3417____3b776490e4(state, value_159, value_161, value_162)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_164 = _Vector([], 0)
                        local_t2p_l5733_9beea4ab5b_164 = _roots.bind(_Cell(value_164))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_166 = _roots.keep(local_t2p_l5733_9beea4ab5b_164)
                    value_167 = value_166
                local_t2p_l5734_93e510f37d_167 = _roots.bind(_Cell(value_167))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l5735_7ddc4ccea6_168 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_170 = local_t2p_l5735_7ddc4ccea6_168
                            value_171 = local_t2p_l5729_dc0f5e1ce0_118
                            if value_171 is None:
                                raise PortableFault(1, None)
                            value_172 = value_171.get()
                            value_173 = len(value_172.cells)
                            value_174 = int(value_173) & ((1 << 64) - 1)
                            value_175 = float(value_174)
                            value_176 = value_170 < value_175
                            value_177 = value_176
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_177:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_178 = local_t2p_l5735_7ddc4ccea6_168
                                value_179 = local_t2p_l5730_171a148829_124
                                value_180 = value_178 != value_179
                                if value_180:
                                    _stmt_stack.append([])
                                    try:
                                        value_181 = local_t2p_l5734_93e510f37d_167.get()
                                        _stmt_stack[-1].append(value_181)
                                        if value_181 is None:
                                            raise PortableFault(1, None)
                                        value_182 = value_181.get()
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = local_t2p_l5729_dc0f5e1ce0_118
                                        if value_183 is None:
                                            raise PortableFault(1, None)
                                        value_184 = value_183.get()
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = local_t2p_l5735_7ddc4ccea6_168
                                        value_186 = value_185
                                        if math.isnan(value_186):
                                            value_186 = 0
                                        elif math.isinf(value_186):
                                            value_186 = ((1 << 64) - 1) if value_186 > 0 else 0
                                        else:
                                            value_186 = int(value_186)
                                        value_187 = int(value_186) & ((1 << 64) - 1)
                                        if value_187 < 0 or value_187 >= len(value_184.cells):
                                            raise PortableFault(1, None)
                                        value_188 = value_184.cells[value_187].get()
                                        value_189 = value_182.capacity
                                        try:
                                            value_182.cells.append(_Cell(value_188))
                                            value_190 = len(value_182.cells)
                                            value_182.capacity = value_189 if value_190 <= value_189 else max(value_190, max(1, value_189 * 2))
                                            if value_182.capacity != value_189:
                                                value_182.owner = object()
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
                                    with _roots.heap.statement_context:
                                        def value_191():
                                            nonlocal local_t2p_l5721_a47ff63655_13, local_t2p_l5730_171a148829_124, local_t2p_l5731_1e5275a3ff_138, local_t2p_l5732_ecdcf36550_156, local_t2p_l5735_7ddc4ccea6_168
                                            try:
                                                local_t2p_l5736_b6c8b1404e_191 = 0.0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_193 = local_t2p_l5736_b6c8b1404e_191
                                                        value_194 = local_t2p_l5725_44426f688c_33.get()
                                                        if value_194 is None:
                                                            raise PortableFault(1, None)
                                                        value_195 = value_194.get()
                                                        value_196 = len(value_195.cells)
                                                        value_197 = int(value_196) & ((1 << 64) - 1)
                                                        value_198 = float(value_197)
                                                        value_199 = value_193 < value_198
                                                        value_200 = value_199
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_200:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_201 = local_t2p_l5734_93e510f37d_167.get()
                                                            _stmt_stack[-1].append(value_201)
                                                            if value_201 is None:
                                                                raise PortableFault(1, None)
                                                            value_202 = value_201.get()
                                                            _stmt_stack[-1].append(value_202)
                                                            value_203 = local_t2p_l5725_44426f688c_33.get()
                                                            _stmt_stack[-1].append(value_203)
                                                            if value_203 is None:
                                                                raise PortableFault(1, None)
                                                            value_204 = value_203.get()
                                                            _stmt_stack[-1].append(value_204)
                                                            value_205 = local_t2p_l5736_b6c8b1404e_191
                                                            value_206 = value_205
                                                            if math.isnan(value_206):
                                                                value_206 = 0
                                                            elif math.isinf(value_206):
                                                                value_206 = ((1 << 64) - 1) if value_206 > 0 else 0
                                                            else:
                                                                value_206 = int(value_206)
                                                            value_207 = int(value_206) & ((1 << 64) - 1)
                                                            if value_207 < 0 or value_207 >= len(value_204.cells):
                                                                raise PortableFault(1, None)
                                                            value_208 = value_204.cells[value_207].get()
                                                            value_209 = value_202.capacity
                                                            try:
                                                                value_202.cells.append(_Cell(value_208))
                                                                value_210 = len(value_202.cells)
                                                                value_202.capacity = value_209 if value_210 <= value_209 else max(value_210, max(1, value_209 * 2))
                                                                if value_202.capacity != value_209:
                                                                    value_202.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        with _roots.heap.statement_context:
                                                            value_211 = None
                                                            try:
                                                                value_213 = local_t2p_l5717_64dff0aa67_0.get()
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = _Cell(value_213)
                                                                _stmt_stack[-1].append(value_214)
                                                                value_215 = local_t2p_l5725_44426f688c_33.get()
                                                                _stmt_stack[-1].append(value_215)
                                                                if value_215 is None:
                                                                    raise PortableFault(1, None)
                                                                value_216 = value_215.get()
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = local_t2p_l5736_b6c8b1404e_191
                                                                value_218 = value_217
                                                                if math.isnan(value_218):
                                                                    value_218 = 0
                                                                elif math.isinf(value_218):
                                                                    value_218 = ((1 << 64) - 1) if value_218 > 0 else 0
                                                                else:
                                                                    value_218 = int(value_218)
                                                                value_219 = int(value_218) & ((1 << 64) - 1)
                                                                if value_219 < 0 or value_219 >= len(value_216.cells):
                                                                    raise PortableFault(1, None)
                                                                value_220 = value_216.cells[value_219].get()
                                                                value_221 = _Cell(value_220)
                                                                _stmt_stack[-1].append(value_221)
                                                                value_222 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_214, value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                if value_222 is None:
                                                                    raise PortableFault(1, None)
                                                                value_223 = value_222.get()
                                                                _stmt_stack[-1].append(value_223)
                                                                value_212 = value_223
                                                            except PortableFault as value_224:
                                                                value_211 = value_224
                                                                value_212 = None
                                                            value_225 = local_t2p_l5718_3ad996c2d8_1.get()
                                                            if value_211 is not None:
                                                                raise value_211
                                                            value_212._cell(5).value = value_225
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        try:
                                                            value_226 = local_t2p_l5736_b6c8b1404e_191
                                                            value_227 = value_226 + 1.0
                                                            local_t2p_l5736_b6c8b1404e_191 = value_227
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_191()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_228 = local_t2p_l5735_7ddc4ccea6_168
                                value_229 = value_228 + 1.0
                                local_t2p_l5735_7ddc4ccea6_168 = value_229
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
                value_230 = None
                try:
                    value_232 = local_t2p_l5722_67c79b6fcf_22
                    if value_232 is None:
                        raise PortableFault(1, None)
                    value_233 = value_232.get()
                    value_231 = value_233
                except PortableFault as value_234:
                    value_230 = value_234
                    value_231 = None
                value_235 = local_t2p_l5734_93e510f37d_167.get()
                if value_230 is not None:
                    raise value_230
                value_231._cell(6).value = value_235
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_236 = None
                try:
                    value_238 = local_t2p_l5717_64dff0aa67_0.get()
                    if value_238 is None:
                        raise PortableFault(1, None)
                    value_239 = value_238.get()
                    value_237 = value_239
                except PortableFault as value_240:
                    value_236 = value_240
                    value_237 = None
                value_241 = local_t2p_l5717_64dff0aa67_0.get()
                if value_241 is None:
                    raise PortableFault(1, None)
                value_242 = value_241.get()
                value_243 = (value_242._fields[5].get() if value_242._addressed & (1 << 5) else value_242._fields[5])
                value_244 = value_243 + 1.0
                if value_236 is not None:
                    raise value_236
                value_237._cell(5).value = value_244
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_245 = None
                try:
                    value_247 = local_t2p_l5717_64dff0aa67_0.get()
                    if value_247 is None:
                        raise PortableFault(1, None)
                    value_248 = value_247.get()
                    value_246 = value_248
                except PortableFault as value_249:
                    value_245 = value_249
                    value_246 = None
                value_250 = local_t2p_l5717_64dff0aa67_0.get()
                if value_250 is None:
                    raise PortableFault(1, None)
                value_251 = value_250.get()
                value_252 = (value_251._fields[4].get() if value_251._addressed & (1 << 4) else value_251._fields[4])
                value_253 = value_252 + 1.0
                if value_245 is not None:
                    raise value_245
                value_246._cell(4).value = value_253
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_254 = local_t2p_l5717_64dff0aa67_0.get()
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = local_t2p_l5718_3ad996c2d8_1.get()
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = local_t2p_l5725_44426f688c_33.get()
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                with _roots.heap.scope_context:
                    try:
                        value_260 = local_t2p_l5720_0efffc9e60_3.get()
                        value_261 = _Cell(value_260)
                        value_262 = _Vector([value_261], 1)
                        local_t2p_l5737_0a57306929_262 = _roots.bind(_Cell(value_262))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_264 = _roots.keep(local_t2p_l5737_0a57306929_262)
                    value_265 = value_264
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = local_t2p_l5731_1e5275a3ff_138
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = local_t2p_l5732_ecdcf36550_156
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = fn_t2p_rt_dom_tree_ts_childrenChanged_282___694eaa3a74(state, value_255, value_257, value_259, value_266, value_268, value_270)
            except (_Return, _Thrown) as _stmt_error:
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
