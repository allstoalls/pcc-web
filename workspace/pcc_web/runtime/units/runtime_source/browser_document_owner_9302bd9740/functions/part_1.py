# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_mutatio_b838bb3894 = False
def fn_t2p_rt_browser_document_owner_ts_mutatio_b838bb3894(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_mutatio_b838bb3894"
    global _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_b838bb3894, unit_232313f05355, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c2ac3f5fb2c9, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f0520b472821, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_b838bb3894:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_b838bb3894 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l50_a93244f920_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = value_3.tag
                value_5 = value_4 == 7
                if value_5:
                    value_7 = local_t2p_l50_a93244f920_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_6 = value_7
                else:
                    value_8 = state.global_t2p_rt_core_ts_objectPrototype_16240____27464886ab.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = _Cell(value_8)
                    _stmt_stack[-1].append(value_9)
                    value_10 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5158____8f4e858e5d(0, [])
                    _stmt_stack[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _stmt_stack[-1].append(value_13)
                    value_14 = unit_232313f05355.fn_t2p_rt_core_ts_newObject_16655____6694462ba1(state, value_11, value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsObjectValue_16057____3ece9b56bf(state, value_15)
                    _stmt_stack[-1].append(value_16)
                    value_6 = value_16
                local_t2p_l51_495981ac44_16 = value_6
                _roots.scopes[-1].append(local_t2p_l51_495981ac44_16)
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l52_4223434bf1_18 = _roots.bind(_Cell(value_18))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l52_4223434bf1_18)
                    value_21 = value_20
                local_t2p_l53_5fc9cb59f5_21 = value_21
                _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l51_495981ac44_16
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("attributeFilter")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l54_0591951947_26 = value_26
                _roots.scopes[-1].append(local_t2p_l54_0591951947_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = local_t2p_l54_0591951947_26
                value_29 = value_28.tag
                value_30 = value_29 != 0
                if value_30:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l54_0591951947_26
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            local_t2p_l55_88de113ff7_33 = value_33
                            _roots.scopes[-1].append(local_t2p_l55_88de113ff7_33)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_35 = local_t2p_l55_88de113ff7_33
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(0.0)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_36, value_37)
                            local_t2p_l56_3eec12e389_38 = value_38
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_40 = local_t2p_l56_3eec12e389_38
                                    value_41 = value_40 >= 0.0
                                    value_42 = value_41
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_42:
                                    break
                                try:
                                    _stmt_stack.append([])
                                    try:
                                        value_43 = local_t2p_l53_5fc9cb59f5_21
                                        if value_43 is None:
                                            raise PortableFault(1, None)
                                        value_44 = value_43.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l55_88de113ff7_33
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = local_t2p_l56_3eec12e389_38
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_46, value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_50)
                                        value_52 = value_44.capacity
                                        try:
                                            value_44.cells.append(_Cell(value_51))
                                            value_53 = len(value_44.cells)
                                            value_44.capacity = value_52 if value_53 <= value_52 else max(value_53, max(1, value_52 * 2))
                                            if value_44.capacity != value_52:
                                                value_44.owner = object()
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
                                        value_54 = local_t2p_l55_88de113ff7_33
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = local_t2p_l56_3eec12e389_38
                                        value_57 = value_56 + 1.0
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_55, value_58)
                                        local_t2p_l56_3eec12e389_38 = value_59
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l51_495981ac44_16
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("attributeOldValue")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l57_b6d032597d_63 = value_63
                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l51_495981ac44_16
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("attributes")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l58_6c79e4146d_68 = value_68
                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_68)
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l51_495981ac44_16
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("characterData")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l59_1390630493_73 = value_73
                _roots.scopes[-1].append(local_t2p_l59_1390630493_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l51_495981ac44_16
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("characterDataOldValue")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                local_t2p_l60_9f8a8b22eb_78 = value_78
                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l51_495981ac44_16
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("childList")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                local_t2p_l61_2f58a2b6a6_85 = value_85
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l51_495981ac44_16
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("subtree")
                _stmt_stack[-1].append(value_89)
                value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                local_t2p_l62_b3013a9588_92 = value_92
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = local_t2p_l54_0591951947_26
                value_95 = value_94.tag
                value_96 = value_95 != 0
                local_t2p_l63_db453540ac_96 = value_96
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l57_b6d032597d_63
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_99)
                local_t2p_l64_adcd6ff785_100 = value_100
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l60_9f8a8b22eb_78
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                local_t2p_l65_f9c133897b_104 = value_104
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l58_6c79e4146d_68
                value_107 = value_106.tag
                value_108 = value_107 == 0
                if value_108:
                    value_110 = local_t2p_l63_db453540ac_96
                    value_111 = value_110
                    if not value_110:
                        value_112 = local_t2p_l57_b6d032597d_63
                        value_113 = value_112.tag
                        value_114 = value_113 != 0
                        value_111 = value_114
                    value_109 = value_111
                else:
                    value_115 = local_t2p_l58_6c79e4146d_68
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_116)
                    value_109 = value_117
                local_t2p_l66_5e235f308e_117 = value_109
            except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l59_1390630493_73
                value_120 = value_119.tag
                value_121 = value_120 == 0
                if value_121:
                    value_123 = local_t2p_l60_9f8a8b22eb_78
                    value_124 = value_123.tag
                    value_125 = value_124 != 0
                    value_122 = value_125
                else:
                    value_126 = local_t2p_l59_1390630493_73
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_127)
                    value_122 = value_128
                local_t2p_l67_c324e1f797_128 = value_122
            except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l66_5e235f308e_117
                value_131 = not (value_130)
                value_132 = value_131
                if value_131:
                    value_133 = local_t2p_l63_db453540ac_96
                    value_134 = value_133
                    if not value_133:
                        value_135 = local_t2p_l64_adcd6ff785_100
                        value_134 = value_135
                    value_132 = value_134
                if value_132:
                    _stmt_stack.append([])
                    try:
                        value_136 = _Cell("MutationObserver attribute options require attributes")
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_136)
                        _stmt_stack[-1].append(value_137)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_138 = local_t2p_l67_c324e1f797_128
                value_139 = not (value_138)
                value_140 = value_139
                if value_139:
                    value_141 = local_t2p_l65_f9c133897b_104
                    value_140 = value_141
                if value_140:
                    _stmt_stack.append([])
                    try:
                        value_142 = _Cell("MutationObserver characterDataOldValue requires characterData")
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_142)
                        _stmt_stack[-1].append(value_143)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_144 = local_t2p_l66_5e235f308e_117
                value_145 = not (value_144)
                value_146 = value_145
                if value_145:
                    value_147 = local_t2p_l61_2f58a2b6a6_85
                    value_148 = not (value_147)
                    value_146 = value_148
                value_149 = value_146
                if value_146:
                    value_150 = local_t2p_l67_c324e1f797_128
                    value_151 = not (value_150)
                    value_149 = value_151
                if value_149:
                    _stmt_stack.append([])
                    try:
                        value_152 = _Cell("MutationObserver requires at least one mutation type")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_152)
                        _stmt_stack[-1].append(value_153)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l49_dfa465f779_0.get()
                        value_155 = local_t2p_l62_b3013a9588_92
                        value_156 = local_t2p_l61_2f58a2b6a6_85
                        value_157 = local_t2p_l66_5e235f308e_117
                        value_158 = local_t2p_l67_c324e1f797_128
                        value_159 = local_t2p_l64_adcd6ff785_100
                        value_160 = local_t2p_l65_f9c133897b_104
                        value_161 = local_t2p_l63_db453540ac_96
                        value_162 = local_t2p_l53_5fc9cb59f5_21
                        with _roots.heap.scope_context:
                            try:
                                value_163 = _Vector([], 0)
                                local_t2p_l68_7c1e8a52bd_163 = _roots.bind(_Cell(value_163))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_165 = _roots.keep(local_t2p_l68_7c1e8a52bd_163)
                            value_166 = value_165
                        value_167 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_Registr_9ae59814bf(value_154, value_155, value_156, value_157, value_158, value_159, value_160, value_161, value_162, value_166))
                        local_t2p_l69_b7c6e616fa_167 = _roots.bind(_Cell(value_167))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = _roots.keep(local_t2p_l69_b7c6e616fa_167)
                    value_170 = value_169
                _roots.operands[0].append(value_170)
                return value_170
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8(state, local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8, unit_232313f05355
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_1ab8580ca8 = True
    with state._heap.frame(state, (local_t2p_l324_b4cf9a5979_0, local_t2p_l325_70cef00322_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'DOMParser': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_3)
                _stmt_stack[-1].append(value_4)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839, unit_232313f05355, unit_557cc4ea44b0, unit_ac73ed8aef22, unit_de618a50001c, unit_e4b3e2c7752e
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source import browser_namespace_379bd08760 as unit_e4b3e2c7752e
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_ef7b8ac839 = True
    with state._heap.frame(state, (local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l331_04a0b96ad3_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = value_5.tag
                value_7 = value_6 != 7
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l330_a7a556d2e6_1.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = local_t2p_l331_04a0b96ad3_2.get()
                    _stmt_stack[-1].append(value_10)
                    if value_10.tag != 7:
                        raise PortableFault(1, None)
                    value_11 = value_10._read(0)
                    _stmt_stack[-1].append(value_11)
                    if not isinstance(value_9, _WeakMap):
                        raise PortableFault(1, "t2p: invalid weak-table handle")
                    value_9.check(state._heap, value_11, 1, "t2p: invalid weak-table handle")
                    value_12 = _roots.keep(value_9.entries.get(id(value_11)))
                    if value_12 is None:
                        value_13 = False
                    else:
                        value_13 = value_12[1]
                    value_14 = _roots.keep(value_13)
                    value_15 = not (value_14)
                    value_8 = value_15
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_16)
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
                value_18 = local_t2p_l332_2e8e5cea2c_3.get()
                _stmt_stack[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _stmt_stack[-1].append(value_19)
                value_20 = len(value_19.cells)
                value_21 = int(value_20) & ((1 << 64) - 1)
                value_22 = float(value_21)
                value_23 = value_22 < 2.0
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l332_2e8e5cea2c_3.get()
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                value_26 = len(value_25.cells)
                                value_27 = int(value_26) & ((1 << 64) - 1)
                                value_28 = float(value_27)
                                local_t2p_l333_c4a0bbdee7_28 = value_28
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = local_t2p_l333_c4a0bbdee7_28
                            value_31 = value_30 == 0.0
                            if value_31:
                                value_32 = "0"
                            else:
                                value_33 = local_t2p_l333_c4a0bbdee7_28
                                value_34 = _roots.keep(_t2p_float_text(value_33, 64, "Decimal"))
                                value_32 = value_34
                            value_35 = _roots.keep(value_32)
                        value_36 = "Failed to execute 'parseFromString' on 'DOMParser': 2 arguments required, but only " + value_35
                        value_37 = value_36 + " present."
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        _roots.operands[0].append(value_39)
                        return value_39
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l332_2e8e5cea2c_3.get()
                _stmt_stack[-1].append(value_40)
                if value_40 is None:
                    raise PortableFault(1, None)
                value_41 = value_40.get()
                _stmt_stack[-1].append(value_41)
                value_42 = 0.0
                if math.isnan(value_42):
                    value_42 = 0
                elif math.isinf(value_42):
                    value_42 = ((1 << 64) - 1) if value_42 > 0 else 0
                else:
                    value_42 = int(value_42)
                value_43 = int(value_42) & ((1 << 64) - 1)
                if value_43 < 0 or value_43 >= len(value_41.cells):
                    raise PortableFault(1, None)
                value_44 = value_41.cells[value_43].get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_45)
                local_t2p_l334_b526001ead_46 = value_46
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l332_2e8e5cea2c_3.get()
                _stmt_stack[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _stmt_stack[-1].append(value_49)
                value_50 = 1.0
                if math.isnan(value_50):
                    value_50 = 0
                elif math.isinf(value_50):
                    value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                else:
                    value_50 = int(value_50)
                value_51 = int(value_50) & ((1 << 64) - 1)
                if value_51 < 0 or value_51 >= len(value_49.cells):
                    raise PortableFault(1, None)
                value_52 = value_49.cells[value_51].get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_136513____e69720e3f5(state, value_53)
                local_t2p_l335_a902c26e78_54 = value_54
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l335_a902c26e78_54
                value_57 = value_56 != "image/svg+xml"
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l335_a902c26e78_54
                        value_59 = "t2p: DOMParser needs its selected document type: " + value_58
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_60)
                        _stmt_stack[-1].append(value_61)
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l329_66e44cccec_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserXmlDocume_d6809e6316(state, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l336_38fbb941ca_64 = value_64
                _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l336_38fbb941ca_64
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                _stmt_stack[-1].append(value_67)
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l334_b526001ead_46
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0(state, value_69, value_71)
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = local_t2p_l336_38fbb941ca_64
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(0.0)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_3_00ca9a0c48(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125(state, local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_308f575125 = True
    with state._heap.frame(state, (local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = None
                try:
                    value_5 = local_t2p_l343_a5205c3b57_1.get()
                    _stmt_stack[-1].append(value_5)
                    if value_5 is None:
                        raise PortableFault(1, None)
                    value_6 = value_5.get()
                    _stmt_stack[-1].append(value_6)
                    value_4 = value_6
                except PortableFault as value_7:
                    value_3 = value_7
                    value_4 = None
                with _roots.heap.scope_context:
                    try:
                        value_8 = _Vector([], 0)
                        local_t2p_l344_14dfc5db96_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l344_14dfc5db96_8)
                    value_11 = value_10
                if value_3 is not None:
                    raise value_3
                value_4._cell(2).value = value_11
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l345_3f7dd99a61_11 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l345_3f7dd99a61_11
                            value_14 = local_t2p_l342_b343c6b969_0.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 < value_18
                            value_20 = value_19
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l343_a5205c3b57_1.get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l342_b343c6b969_0.get()
                                _stmt_stack[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l345_3f7dd99a61_11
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
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSameValue_137749____3e6d695187(state, value_24, value_33)
                                if value_34:
                                    with _roots.heap.statement_context:
                                        def value_35():
                                            nonlocal local_t2p_l345_3f7dd99a61_11
                                            try:
                                                value_36 = local_t2p_l345_3f7dd99a61_11
                                                value_37 = value_36 + 1.0
                                                local_t2p_l346_6915abd1f2_37 = value_37
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_39 = local_t2p_l346_6915abd1f2_37
                                                        value_40 = local_t2p_l342_b343c6b969_0.get()
                                                        if value_40 is None:
                                                            raise PortableFault(1, None)
                                                        value_41 = value_40.get()
                                                        value_42 = len(value_41.cells)
                                                        value_43 = int(value_42) & ((1 << 64) - 1)
                                                        value_44 = float(value_43)
                                                        value_45 = value_39 < value_44
                                                        value_46 = value_45
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_46:
                                                        break
                                                    try:
                                                        try:
                                                            value_47 = None
                                                            try:
                                                                value_49 = local_t2p_l342_b343c6b969_0.get()
                                                                if value_49 is None:
                                                                    raise PortableFault(1, None)
                                                                value_50 = value_49.get()
                                                                value_48 = value_50
                                                            except PortableFault as value_51:
                                                                value_47 = value_51
                                                                value_48 = None
                                                            value_52 = local_t2p_l346_6915abd1f2_37
                                                            value_53 = value_52 - 1.0
                                                            value_54 = value_53
                                                            if math.isnan(value_54):
                                                                value_54 = 0
                                                            elif math.isinf(value_54):
                                                                value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                                                            else:
                                                                value_54 = int(value_54)
                                                            value_55 = int(value_54) & ((1 << 64) - 1)
                                                            value_56 = local_t2p_l342_b343c6b969_0.get()
                                                            if value_56 is None:
                                                                raise PortableFault(1, None)
                                                            value_57 = value_56.get()
                                                            value_58 = local_t2p_l346_6915abd1f2_37
                                                            value_59 = value_58
                                                            if math.isnan(value_59):
                                                                value_59 = 0
                                                            elif math.isinf(value_59):
                                                                value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                                            else:
                                                                value_59 = int(value_59)
                                                            value_60 = int(value_59) & ((1 << 64) - 1)
                                                            if value_60 < 0 or value_60 >= len(value_57.cells):
                                                                raise PortableFault(1, None)
                                                            value_61 = value_57.cells[value_60].get()
                                                            if value_47 is not None:
                                                                raise value_47
                                                            if value_55 < 0 or value_55 >= len(value_48.cells):
                                                                raise PortableFault(1, None)
                                                            value_48.cells[value_55].value = value_61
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
                                                            value_62 = local_t2p_l346_6915abd1f2_37
                                                            value_63 = value_62 + 1.0
                                                            local_t2p_l346_6915abd1f2_37 = value_63
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_35()
                                    with _roots.heap.statement_context:
                                        value_64 = local_t2p_l342_b343c6b969_0.get()
                                        _stmt_stack[-1].append(value_64)
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = len(value_65.cells)
                                        value_67 = int(value_66) & ((1 << 64) - 1)
                                        value_68 = value_67 > 0
                                        if value_68:
                                            def value_69():
                                                nonlocal local_t2p_l345_3f7dd99a61_11
                                                with _roots.heap.statement_context:
                                                    value_70 = local_t2p_l342_b343c6b969_0.get()
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = local_t2p_l342_b343c6b969_0.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    if value_71 is None:
                                                        raise PortableFault(1, None)
                                                    value_72 = value_71.get()
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = len(value_72.cells)
                                                    value_74 = int(value_73) & ((1 << 64) - 1)
                                                    value_75 = value_74 - 1
                                                    value_76 = int(value_75) & ((1 << 64) - 1)
                                                    if value_70 is None:
                                                        raise PortableFault(1, None)
                                                    value_77 = value_70.get()
                                                    _stmt_stack[-1].append(value_77)
                                                    if value_76 < 0 or value_76 > len(value_77.cells):
                                                        raise PortableFault(1, None)
                                                    for value_78 in value_77.cells[value_76:]:
                                                        value_78.clear()
                                                    del value_77.cells[value_76:]
                                            value_69()
                                        else:
                                            pass
                                    try:
                                        return None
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
                                value_79 = local_t2p_l345_3f7dd99a61_11
                                value_80 = value_79 + 1.0
                                local_t2p_l345_3f7dd99a61_11 = value_80
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        except _Continue:
                            continue
                        except _Break:
                            break
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3, local_t2p_l370_2b87c65c33_4, local_t2p_l371_6ecd3c440e_5, local_t2p_l372_e9c71ca793_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d4a918f8e741, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_4fbb38d417 = True
    with state._heap.frame(state, (local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3, local_t2p_l370_2b87c65c33_4, local_t2p_l371_6ecd3c440e_5, local_t2p_l372_e9c71ca793_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l367_14d9630820_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l371_6ecd3c440e_5.get()
                _stmt_stack[-1].append(value_9)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_10 = value_8.invoke(value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l373_fd1ef3ff75_10 = value_10
                _roots.scopes[-1].append(local_t2p_l373_fd1ef3ff75_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l370_2b87c65c33_4.get()
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l372_e9c71ca793_6.get()
                _stmt_stack[-1].append(value_13)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_14 = value_12.invoke("observe", value_13)
                local_t2p_l374_9ec5c4477e_14 = value_14
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l372_e9c71ca793_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l375_d66d67585e_19 = value_19
                _roots.scopes[-1].append(local_t2p_l375_d66d67585e_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = _Cell("ResizeObserver")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("observe")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_21, value_22)
                local_t2p_l376_fb16f85676_23 = value_23
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l375_d66d67585e_19
                value_26 = value_25.tag
                value_27 = value_26 != 7
                value_28 = value_27
                if value_27:
                    value_29 = local_t2p_l375_d66d67585e_19
                    value_30 = value_29.tag
                    value_31 = value_30 != 0
                    value_28 = value_31
                value_32 = value_28
                if value_28:
                    value_33 = local_t2p_l375_d66d67585e_19
                    value_34 = value_33.tag
                    value_35 = value_34 != 1
                    value_32 = value_35
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l376_fb16f85676_23
                        value_37 = value_36 + "The provided value is not of type 'ResizeObserverOptions'."
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        _roots.operands[0].append(value_39)
                        return value_39
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l375_d66d67585e_19
                value_41 = value_40.tag
                value_42 = value_41 == 7
                if value_42:
                    value_44 = local_t2p_l375_d66d67585e_19
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell("box")
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_43 = value_47
                else:
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                    _stmt_stack[-1].append(value_48)
                    value_43 = value_48
                local_t2p_l377_3c3776ac74_48 = value_43
                _roots.scopes[-1].append(local_t2p_l377_3c3776ac74_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l376_fb16f85676_23
                value_51 = value_50 + "Failed to read the 'box' property from 'ResizeObserverOptions': "
                local_t2p_l378_4cbf8bf8ea_51 = value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l377_3c3776ac74_48
                value_54 = value_53.tag
                value_55 = value_54 == 0
                if value_55:
                    value_56 = "content-box"
                else:
                    value_57 = local_t2p_l377_3c3776ac74_48
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l378_4cbf8bf8ea_51
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_58, value_60)
                    value_56 = value_61
                local_t2p_l379_bc5cb47596_61 = value_56
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l379_bc5cb47596_61
                value_64 = value_63 != "border-box"
                value_65 = value_64
                if value_64:
                    value_66 = local_t2p_l379_bc5cb47596_61
                    value_67 = value_66 != "content-box"
                    value_65 = value_67
                value_68 = value_65
                if value_65:
                    value_69 = local_t2p_l379_bc5cb47596_61
                    value_70 = value_69 != "device-pixel-content-box"
                    value_68 = value_70
                if value_68:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l378_4cbf8bf8ea_51
                        value_72 = value_71 + "The provided value '"
                        value_73 = local_t2p_l379_bc5cb47596_61
                        value_74 = value_72 + value_73
                        value_75 = value_74 + "' is not a valid enum value of type ResizeObserverBoxOptions."
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_76)
                        _stmt_stack[-1].append(value_77)
                        _roots.operands[0].append(value_77)
                        return value_77
                    except (_Return, _Thrown) as _stmt_error:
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
                try:
                    local_t2p_l380_2a14d53fa9_77 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_79 = local_t2p_l380_2a14d53fa9_77
                            value_80 = local_t2p_l373_fd1ef3ff75_10
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            value_82 = (value_81._fields[2].get() if value_81._addressed & (1 << 2) else value_81._fields[2])
                            if value_82 is None:
                                raise PortableFault(1, None)
                            value_83 = value_82.get()
                            value_84 = len(value_83.cells)
                            value_85 = int(value_84) & ((1 << 64) - 1)
                            value_86 = float(value_85)
                            value_87 = value_79 < value_86
                            value_88 = value_87
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_88:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l373_fd1ef3ff75_10
                                if value_89 is None:
                                    raise PortableFault(1, None)
                                value_90 = value_89.get()
                                _stmt_stack[-1].append(value_90)
                                value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
                                _stmt_stack[-1].append(value_91)
                                if value_91 is None:
                                    raise PortableFault(1, None)
                                value_92 = value_91.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l380_2a14d53fa9_77
                                value_94 = value_93
                                if math.isnan(value_94):
                                    value_94 = 0
                                elif math.isinf(value_94):
                                    value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                                else:
                                    value_94 = int(value_94)
                                value_95 = int(value_94) & ((1 << 64) - 1)
                                if value_95 < 0 or value_95 >= len(value_92.cells):
                                    raise PortableFault(1, None)
                                value_96 = value_92.cells[value_95].get()
                                _stmt_stack[-1].append(value_96)
                                if value_96 is None:
                                    raise PortableFault(1, None)
                                value_97 = value_96.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = (value_97._fields[0].get() if value_97._addressed & (1 << 0) else value_97._fields[0])
                                value_99 = local_t2p_l374_9ec5c4477e_14
                                value_100 = value_98 == value_99
                                if value_100:
                                    with _roots.heap.statement_context:
                                        value_101 = local_t2p_l373_fd1ef3ff75_10
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = (value_102._fields[2].get() if value_102._addressed & (1 << 2) else value_102._fields[2])
                                        _stmt_stack[-1].append(value_103)
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l380_2a14d53fa9_77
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
                                        _stmt_stack[-1].append(value_108)
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = (value_109._fields[1].get() if value_109._addressed & (1 << 1) else value_109._fields[1])
                                        value_111 = local_t2p_l379_bc5cb47596_61
                                        value_112 = value_110 == value_111
                                        if value_112:
                                            def value_113():
                                                nonlocal local_t2p_l374_9ec5c4477e_14, local_t2p_l376_fb16f85676_23, local_t2p_l378_4cbf8bf8ea_51, local_t2p_l379_bc5cb47596_61, local_t2p_l380_2a14d53fa9_77
                                                with _roots.heap.statement_context:
                                                    value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                                                    _stmt_stack[-1].append(value_114)
                                                    _roots.operands[0].append(value_114)
                                                    return (value_114,)
                                            _forwarded = value_113()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_115 = local_t2p_l369_94f30f14f9_3.get()
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = local_t2p_l373_fd1ef3ff75_10
                                        if value_116 is None:
                                            raise PortableFault(1, None)
                                        value_117 = value_116.get()
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = (value_117._fields[2].get() if value_117._addressed & (1 << 2) else value_117._fields[2])
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = local_t2p_l380_2a14d53fa9_77
                                        if value_115 is None:
                                            raise PortableFault(1, None)
                                        value_120 = value_115.invoke(value_118, value_119)
                                    with _roots.heap.statement_context:
                                        raise _Break()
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
                                value_121 = local_t2p_l380_2a14d53fa9_77
                                value_122 = value_121 + 1.0
                                local_t2p_l380_2a14d53fa9_77 = value_122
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
                value_123 = local_t2p_l373_fd1ef3ff75_10
                if value_123 is None:
                    raise PortableFault(1, None)
                value_124 = value_123.get()
                _stmt_stack[-1].append(value_124)
                value_125 = (value_124._fields[2].get() if value_124._addressed & (1 << 2) else value_124._fields[2])
                _stmt_stack[-1].append(value_125)
                if value_125 is None:
                    raise PortableFault(1, None)
                value_126 = value_125.get()
                _stmt_stack[-1].append(value_126)
                value_127 = len(value_126.cells)
                value_128 = int(value_127) & ((1 << 64) - 1)
                value_129 = float(value_128)
                value_130 = value_129 == 0.0
                if value_130:
                    _stmt_stack.append([])
                    try:
                        value_131 = local_t2p_l368_362cc58a57_2.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l373_fd1ef3ff75_10
                        if value_131 is None:
                            raise PortableFault(1, None)
                        value_133 = value_131.invoke(value_132)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_134 = local_t2p_l366_a68c10f84e_0.get()
                        _stmt_stack[-1].append(value_134)
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l373_fd1ef3ff75_10
                        value_137 = value_135.capacity
                        try:
                            value_135.cells.append(_Cell(value_136))
                            value_138 = len(value_135.cells)
                            value_135.capacity = value_137 if value_138 <= value_137 else max(value_138, max(1, value_137 * 2))
                            if value_135.capacity != value_137:
                                value_135.owner = object()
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
                value_139 = local_t2p_l373_fd1ef3ff75_10
                if value_139 is None:
                    raise PortableFault(1, None)
                value_140 = value_139.get()
                _stmt_stack[-1].append(value_140)
                value_141 = (value_140._fields[2].get() if value_140._addressed & (1 << 2) else value_140._fields[2])
                _stmt_stack[-1].append(value_141)
                if value_141 is None:
                    raise PortableFault(1, None)
                value_142 = value_141.get()
                _stmt_stack[-1].append(value_142)
                with _roots.heap.scope_context:
                    try:
                        value_143 = local_t2p_l374_9ec5c4477e_14
                        value_144 = local_t2p_l379_bc5cb47596_61
                        value_145 = -(1.0)
                        value_146 = -(1.0)
                        value_147 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeW_11689e196f(value_143, value_144, value_145, value_146)
                        local_t2p_l381_1f63369ed3_147 = _roots.bind(_Cell(value_147))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_149 = _roots.keep(local_t2p_l381_1f63369ed3_147)
                    value_150 = value_149
                value_151 = value_142.capacity
                try:
                    value_142.cells.append(_Cell(value_150))
                    value_152 = len(value_142.cells)
                    value_142.capacity = value_151 if value_152 <= value_151 else max(value_152, max(1, value_151 * 2))
                    if value_142.capacity != value_151:
                        value_142.owner = object()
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
                value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17(state, local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3, local_t2p_l438_aa2616c465_4, local_t2p_l439_3c123da189_5, local_t2p_l440_8d797c0d3a_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17, unit_232313f05355, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0a72951b17 = True
    with state._heap.frame(state, (local_t2p_l434_82ee72bd7a_0, local_t2p_l435_db9aa165d2_1, local_t2p_l436_f9299e6a57_2, local_t2p_l437_889804e607_3, local_t2p_l438_aa2616c465_4, local_t2p_l439_3c123da189_5, local_t2p_l440_8d797c0d3a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l440_8d797c0d3a_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l441_8510a59661_11 = value_11
                _roots.scopes[-1].append(local_t2p_l441_8510a59661_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l441_8510a59661_11
                value_14 = value_13.tag
                value_15 = value_14 != 7
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l441_8510a59661_11
                    value_18 = value_17.tag
                    value_19 = value_18 != 1
                    value_16 = value_19
                value_20 = value_16
                if value_16:
                    value_21 = local_t2p_l441_8510a59661_11
                    value_22 = value_21.tag
                    value_23 = value_22 != 0
                    value_20 = value_23
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l438_aa2616c465_4.get()
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("fromRect")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_25, value_26)
                        value_28 = value_27 + "The provided value is not of type 'DOMRectInit'."
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = [_Cell(item) for item in (0.0, 0.0, 0.0, 0.0,)]
                        value_32 = _Vector(value_31, 4)
                        local_t2p_l442_981916214f_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l442_981916214f_32)
                    value_35 = value_34
                local_t2p_l443_7cdff1acde_35 = value_35
                _roots.scopes[-1].append(local_t2p_l443_7cdff1acde_35)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = [_Cell(item) for item in (3.0, 2.0, 0.0, 1.0,)]
                        value_38 = _Vector(value_37, 4)
                        local_t2p_l444_0c7325cf67_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l444_0c7325cf67_38)
                    value_41 = value_40
                local_t2p_l445_8af2c7bced_41 = value_41
                _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l441_8510a59661_11
                value_44 = value_43.tag
                value_45 = value_44 == 7
                if value_45:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l446_a340583acc_45 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_47 = local_t2p_l446_a340583acc_45
                                    value_48 = value_47 < 4.0
                                    value_49 = value_48
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_49:
                                    break
                                try:
                                    try:
                                        value_50 = local_t2p_l445_8af2c7bced_41
                                        if value_50 is None:
                                            raise PortableFault(1, None)
                                        value_51 = value_50.get()
                                        value_52 = local_t2p_l446_a340583acc_45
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
                                        local_t2p_l447_55e12650b7_55 = value_55
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_57 = None
                                        try:
                                            value_59 = local_t2p_l443_7cdff1acde_35
                                            if value_59 is None:
                                                raise PortableFault(1, None)
                                            value_60 = value_59.get()
                                            _stmt_stack[-1].append(value_60)
                                            value_58 = value_60
                                        except PortableFault as value_61:
                                            value_57 = value_61
                                            value_58 = None
                                        value_62 = local_t2p_l447_55e12650b7_55
                                        value_63 = value_62
                                        if math.isnan(value_63):
                                            value_63 = 0
                                        elif math.isinf(value_63):
                                            value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                        else:
                                            value_63 = int(value_63)
                                        value_64 = int(value_63) & ((1 << 64) - 1)
                                        value_65 = local_t2p_l435_db9aa165d2_1.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l441_8510a59661_11
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l434_82ee72bd7a_0.get()
                                        _stmt_stack[-1].append(value_68)
                                        if value_68 is None:
                                            raise PortableFault(1, None)
                                        value_69 = value_68.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = local_t2p_l447_55e12650b7_55
                                        value_71 = value_70
                                        if math.isnan(value_71):
                                            value_71 = 0
                                        elif math.isinf(value_71):
                                            value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                        else:
                                            value_71 = int(value_71)
                                        value_72 = int(value_71) & ((1 << 64) - 1)
                                        if value_72 < 0 or value_72 >= len(value_69.cells):
                                            raise PortableFault(1, None)
                                        value_73 = value_69.cells[value_72].get()
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_76 = value_65.invoke(value_75)
                                        if value_57 is not None:
                                            raise value_57
                                        if value_64 < 0 or value_64 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_58.cells[value_64].value = value_76
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_77 = local_t2p_l446_a340583acc_45
                                        value_78 = value_77 + 1.0
                                        local_t2p_l446_a340583acc_45 = value_78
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
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l436_f9299e6a57_2.get()
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l437_889804e607_3.get()
                value_81 = not (value_80)
                value_82 = local_t2p_l443_7cdff1acde_35
                if value_82 is None:
                    raise PortableFault(1, None)
                value_83 = value_82.get()
                _stmt_stack[-1].append(value_83)
                value_84 = 0.0
                if math.isnan(value_84):
                    value_84 = 0
                elif math.isinf(value_84):
                    value_84 = ((1 << 64) - 1) if value_84 > 0 else 0
                else:
                    value_84 = int(value_84)
                value_85 = int(value_84) & ((1 << 64) - 1)
                if value_85 < 0 or value_85 >= len(value_83.cells):
                    raise PortableFault(1, None)
                value_86 = value_83.cells[value_85].get()
                value_87 = local_t2p_l443_7cdff1acde_35
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _stmt_stack[-1].append(value_88)
                value_89 = 1.0
                if math.isnan(value_89):
                    value_89 = 0
                elif math.isinf(value_89):
                    value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                else:
                    value_89 = int(value_89)
                value_90 = int(value_89) & ((1 << 64) - 1)
                if value_90 < 0 or value_90 >= len(value_88.cells):
                    raise PortableFault(1, None)
                value_91 = value_88.cells[value_90].get()
                value_92 = local_t2p_l443_7cdff1acde_35
                if value_92 is None:
                    raise PortableFault(1, None)
                value_93 = value_92.get()
                _stmt_stack[-1].append(value_93)
                value_94 = 2.0
                if math.isnan(value_94):
                    value_94 = 0
                elif math.isinf(value_94):
                    value_94 = ((1 << 64) - 1) if value_94 > 0 else 0
                else:
                    value_94 = int(value_94)
                value_95 = int(value_94) & ((1 << 64) - 1)
                if value_95 < 0 or value_95 >= len(value_93.cells):
                    raise PortableFault(1, None)
                value_96 = value_93.cells[value_95].get()
                value_97 = local_t2p_l443_7cdff1acde_35
                if value_97 is None:
                    raise PortableFault(1, None)
                value_98 = value_97.get()
                _stmt_stack[-1].append(value_98)
                value_99 = 3.0
                if math.isnan(value_99):
                    value_99 = 0
                elif math.isinf(value_99):
                    value_99 = ((1 << 64) - 1) if value_99 > 0 else 0
                else:
                    value_99 = int(value_99)
                value_100 = int(value_99) & ((1 << 64) - 1)
                if value_100 < 0 or value_100 >= len(value_98.cells):
                    raise PortableFault(1, None)
                value_101 = value_98.cells[value_100].get()
                if value_79 is None:
                    raise PortableFault(1, None)
                value_102 = value_79.invoke(value_81, value_86, value_91, value_96, value_101)
                _stmt_stack[-1].append(value_102)
                _roots.operands[0].append(value_102)
                return value_102
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_cc1923c329 = True
    with state._heap.frame(state, (local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l454_5c168e2a85_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l456_b9221b7e47_2.get()
                _stmt_stack[-1].append(value_6)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6, True)
                _stmt_stack[-1].append(value_7)
                local_t2p_l458_738c2d6f83_7 = value_7
                _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = None
                try:
                    value_11 = local_t2p_l458_738c2d6f83_7
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _stmt_stack[-1].append(value_12)
                    value_10 = value_12
                except PortableFault as value_13:
                    value_9 = value_13
                    value_10 = None
                value_14 = local_t2p_l455_0676711305_1.get()
                value_15 = value_14
                if math.isnan(value_15):
                    value_15 = 0
                elif math.isinf(value_15):
                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                else:
                    value_15 = int(value_15)
                value_16 = int(value_15) & ((1 << 64) - 1)
                value_17 = local_t2p_l457_5c93c63624_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_21)
                if value_9 is not None:
                    raise value_9
                if value_16 < 0 or value_16 >= len(value_10.cells):
                    raise PortableFault(1, None)
                value_10.cells[value_16].value = value_22
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsUndefined_15650____a3c9cf1161(state)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1, local_t2p_l481_b96326ab50_2, local_t2p_l482_951451dd01_3, local_t2p_l483_22f2ebc3d5_4, local_t2p_l484_6f79ce13b2_5, local_t2p_l485_5c45851d91_6):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19, unit_232313f05355, unit_557cc4ea44b0, unit_7b3fe7ddb961, unit_ac73ed8aef22, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_6ac540ad19 = True
    with state._heap.frame(state, (local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1, local_t2p_l481_b96326ab50_2, local_t2p_l482_951451dd01_3, local_t2p_l483_22f2ebc3d5_4, local_t2p_l484_6f79ce13b2_5, local_t2p_l485_5c45851d91_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l479_05409d6a8c_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l484_6f79ce13b2_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Element")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__2cd40002ce(state, value_9, value_11, value_12)
                local_t2p_l486_cac44bebe9_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l479_05409d6a8c_0.get()
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l486_cac44bebe9_13
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_18, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l487_b0a398fc1c_21 = value_21
                _roots.scopes[-1].append(local_t2p_l487_b0a398fc1c_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l482_951451dd01_3.get()
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l487_b0a398fc1c_21
                    if value_25 is None:
                        raise PortableFault(1, None)
                    value_26 = value_25.get()
                    _stmt_stack[-1].append(value_26)
                    value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                    value_28 = value_27 != "http://www.w3.org/1999/xhtml"
                    value_24 = value_28
                if value_24:
                    _stmt_stack.append([])
                    try:
                        value_29 = _Cell("Illegal invocation")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsThrowTypeError_114441___fcf785a5c9(state, value_29)
                        _stmt_stack[-1].append(value_30)
                        _roots.operands[0].append(value_30)
                        return value_30
                    except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l486_cac44bebe9_13
                local_t2p_l488_78b76163f2_31 = value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_33 = local_t2p_l488_78b76163f2_31
                        value_34 = value_33 > 0.0
                        value_35 = value_34
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_35:
                        break
                    try:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l479_05409d6a8c_0.get()
                            _stmt_stack[-1].append(value_36)
                            if value_36 is None:
                                raise PortableFault(1, None)
                            value_37 = value_36.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l488_78b76163f2_31
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_39, value_41)
                            _stmt_stack[-1].append(value_42)
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = (value_43._fields[5].get() if value_43._addressed & (1 << 5) else value_43._fields[5])
                            local_t2p_l488_78b76163f2_31 = value_44
                        except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l488_78b76163f2_31
                value_46 = value_45 < 0.0
                if value_46:
                    _stmt_stack.append([])
                    try:
                        value_47 = _Cell(0.0)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_47)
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
                value_49 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_49)
                if value_49 is None:
                    raise PortableFault(1, None)
                value_50 = value_49.get()
                _stmt_stack[-1].append(value_50)
                value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                _stmt_stack[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l480_3616a0eccc_1.get()
                _stmt_stack[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _stmt_stack[-1].append(value_54)
                value_55 = (value_54._fields[1].get() if value_54._addressed & (1 << 1) else value_54._fields[1])
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l486_cac44bebe9_13
                if value_55 is None:
                    raise PortableFault(1, None)
                value_57 = value_55.invoke(value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l489_42336b02b8_57 = value_57
                _roots.scopes[-1].append(local_t2p_l489_42336b02b8_57)
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l489_42336b02b8_57
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _stmt_stack[-1].append(value_60)
                value_61 = len(value_60.cells)
                value_62 = int(value_61) & ((1 << 64) - 1)
                value_63 = float(value_62)
                value_64 = value_63 != 1.0
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l481_b96326ab50_2.get()
                        value_66 = "t2p: " + value_65
                        value_67 = value_66 + " needs a measured element at "
                        with _roots.heap.scope_context:
                            try:
                                value_68 = local_t2p_l486_cac44bebe9_13
                                local_t2p_l490_58e23165ad_68 = value_68
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_70 = local_t2p_l490_58e23165ad_68
                            value_71 = value_70 == 0.0
                            if value_71:
                                value_72 = "0"
                            else:
                                value_73 = local_t2p_l490_58e23165ad_68
                                value_74 = _roots.keep(_t2p_float_text(value_73, 64, "Decimal"))
                                value_72 = value_74
                            value_75 = _roots.keep(value_72)
                        value_76 = value_67 + value_75
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_77)
                        _stmt_stack[-1].append(value_78)
                        _roots.operands[0].append(value_78)
                        return value_78
                    except (_Return, _Thrown) as _stmt_error:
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
                value_79 = local_t2p_l489_42336b02b8_57
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79.get()
                value_81 = 0.0
                if math.isnan(value_81):
                    value_81 = 0
                elif math.isinf(value_81):
                    value_81 = ((1 << 64) - 1) if value_81 > 0 else 0
                else:
                    value_81 = int(value_81)
                value_82 = int(value_81) & ((1 << 64) - 1)
                if value_82 < 0 or value_82 >= len(value_80.cells):
                    raise PortableFault(1, None)
                value_83 = value_80.cells[value_82].get()
                local_t2p_l491_126243e8fb_83 = value_83
                _roots.scopes[-1].append(local_t2p_l491_126243e8fb_83)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_85 = local_t2p_l482_951451dd01_3.get()
                if value_85:
                    value_87 = local_t2p_l483_22f2ebc3d5_4.get()
                    if value_87:
                        value_89 = local_t2p_l491_126243e8fb_83
                        if value_89 is None:
                            raise PortableFault(1, None)
                        value_90 = value_89.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = (value_90._fields[2].get() if value_90._addressed & (1 << 2) else value_90._fields[2])
                        value_88 = value_91
                    else:
                        value_92 = local_t2p_l491_126243e8fb_83
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = (value_93._fields[3].get() if value_93._addressed & (1 << 3) else value_93._fields[3])
                        value_88 = value_94
                    value_86 = value_88
                else:
                    value_95 = local_t2p_l483_22f2ebc3d5_4.get()
                    if value_95:
                        value_97 = local_t2p_l491_126243e8fb_83
                        if value_97 is None:
                            raise PortableFault(1, None)
                        value_98 = value_97.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = (value_98._fields[11].get() if value_98._addressed & (1 << 11) else value_98._fields[11])
                        value_96 = value_99
                    else:
                        value_100 = local_t2p_l491_126243e8fb_83
                        if value_100 is None:
                            raise PortableFault(1, None)
                        value_101 = value_100.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = (value_101._fields[12].get() if value_101._addressed & (1 << 12) else value_101._fields[12])
                        value_96 = value_102
                    value_86 = value_96
                local_t2p_l492_e3178678e3_102 = value_86
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = local_t2p_l492_e3178678e3_102
                value_105 = value_104 + 0.5
                local_t2p_l493_fa8f39ed4f_105 = value_105
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l493_fa8f39ed4f_105
                value_108 = local_t2p_l493_fa8f39ed4f_105
                if 1.0 == 0.0:
                    value_109 = float('nan')
                else:
                    try:
                        value_109 = math.fmod(value_108, 1.0)
                    except ValueError:
                        value_109 = float('nan')
                value_110 = value_107 - value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_111)
                _stmt_stack[-1].append(value_112)
                _roots.operands[0].append(value_112)
                return value_112
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e(state, local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e, unit_73e301235121, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e = True
    with state._heap.frame(state, (local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l527_e0c5459c24_1.get()
                _stmt_stack[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _stmt_stack[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l527_e0c5459c24_1.get()
                _stmt_stack[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _stmt_stack[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l526_573d1a5220_0.get()
                        _stmt_stack[-1].append(value_11)
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l527_e0c5459c24_1.get()
                        _stmt_stack[-1].append(value_17)
                        if value_17 is None:
                            raise PortableFault(1, None)
                        value_18 = value_17.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _roots.keep(_Vector([value_16, value_20], 2))
                        local_t2p_l528_c499f3437c_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l528_c499f3437c_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCall_89086____e1eaa2cd22(state, value_6, value_10, value_25)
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
            return None
        except _Return as returned:
            return returned.value
