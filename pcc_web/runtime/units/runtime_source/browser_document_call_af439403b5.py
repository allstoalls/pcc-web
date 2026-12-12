# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778 = False
def fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778(state, local_t2p_l6836_b59aacb286_0, local_t2p_l6837_2e3117e447_1, local_t2p_l6838_d01bb9bb8c_2):
    "Generated function: fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778"
    global _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778, unit_5f1acd6a945c, unit_68caf223e804, unit_8bbb157562b1, unit_978244ecfe9e, unit_fa6768f26563
    if not _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_web.runtime.units.runtime_source import browser_document_owner_9302bd9740 as unit_68caf223e804
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_browser_document_call_ts_jsBrowse_ab189bb778 = True
    with state._heap.frame(state, (local_t2p_l6836_b59aacb286_0, local_t2p_l6837_2e3117e447_1, local_t2p_l6838_d01bb9bb8c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l6837_2e3117e447_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = local_t2p_l6837_2e3117e447_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l6837_2e3117e447_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_8972484688(state, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l6838_d01bb9bb8c_2.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_13, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l6839_302f9c3791_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l6836_b59aacb286_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e(state, _Cell(argument0))
                    def clone():
                        return value_21()
                    return _Function(fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e, invoke, clone, state._function_code(fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812, invoke, clone, state._function_code(fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_68caf223e804.fn_t2p_rt_browser_document_owner_ts_jsBrows_a4e47b0e65(state, value_20, value_23, value_26)
                _roots.operands[-1].append(value_27)
                local_t2p_l6840_d19d45e9ab_27 = _roots.bind(_Cell(value_27))
            with _roots.heap.statement_context:
                value_29 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_31 = local_t2p_l6839_302f9c3791_16.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = local_t2p_l6840_d19d45e9ab_27.get()
                                    if value_36 is None:
                                        raise PortableFault(1, None)
                                    value_37 = value_36.get()
                                    value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                                    value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                    value_42 = _Cell(value_41)
                                    value_43 = local_t2p_l6840_d19d45e9ab_27.get()
                                    if value_43 is None:
                                        raise PortableFault(1, None)
                                    value_44 = value_43.get()
                                    value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                    value_47 = _Cell(value_46)
                                    value_48 = _Vector([value_42, value_47], 2)
                                    local_t2p_l6841_6fb87f4140_48 = _roots.bind(_Cell(value_48))
                                finally:
                                    _roots.heap.poll()
                                value_50 = _roots.keep(local_t2p_l6841_6fb87f4140_48)
                                value_51 = _roots.keep(value_50)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_33, value_35, value_52)
                            _roots.operands[-1].append(value_53)
                            raise _Return(value_53)
                    except _Thrown as value_30:
                        raise
                except BaseException as value_30:
                    value_29 = value_30
                if not isinstance(value_29, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_29):
                            with _roots.heap.statement_context:
                                value_54 = local_t2p_l6840_d19d45e9ab_27.get()
                                _roots.operands[-1].append(value_54)
                                if value_54 is None:
                                    raise PortableFault(1, None)
                                value_55 = value_54.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = (value_55._fields[14].get() if value_55._addressed & (1 << 14) else value_55._fields[14])
                                _roots.operands[-1].append(value_56)
                                if value_56 is None:
                                    raise PortableFault(1, None)
                                value_57 = value_56.invoke()
                    except BaseException as value_30:
                        value_29 = value_30
                if value_29 is not None:
                    raise value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e(state, local_t2p_l6842_6a1ce12894_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_call_ts_t2p_stat_099258654e"
    with state._heap.frame(state, (local_t2p_l6842_6a1ce12894_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6842_6a1ce12894_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                raise _Thrown("_exception_37f69ecb266d05", value_3, True)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812 = False
def fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812(state, local_t2p_l6843_050d438111_0):
    "Generated function: fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812"
    global _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812, unit_51fda80c043a, unit_73e301235121, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_call_ts_t2p_stat_c8f152e812 = True
    with state._heap.frame(state, (local_t2p_l6843_050d438111_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l6843_050d438111_0.get()
                value_3 = value_2 == "Object"
                if value_3:
                    with _roots.heap.statement_context:
                        value_4 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectGlobal_259632____29b3134df6(state)
                        _roots.operands[-1].append(value_4)
                        _roots.operands[0].append(value_4)
                        return value_4
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = local_t2p_l6843_050d438111_0.get()
                value_6 = value_5 == "Reflect"
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsReflectGlobal_178193____cc69b3fda9(state)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l6843_050d438111_0.get()
                value_9 = "t2p: browser component global requires independent admission: " + value_8
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
