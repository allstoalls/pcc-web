# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_mutatio_31aafc5756 = False
def fn_t2p_rt_browser_document_owner_ts_mutatio_31aafc5756(state, local_t2p_l10982_feb2082898_0, local_t2p_l10983_d88ef2dfbf_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_mutatio_31aafc5756"
    global _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_31aafc5756, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c2ac3f5fb2c9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_31aafc5756:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_mutatio_31aafc5756 = True
    with state._heap.frame(state, (local_t2p_l10982_feb2082898_0, local_t2p_l10983_d88ef2dfbf_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l10983_d88ef2dfbf_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._read_tag_722c8d56560652(value_3, _roots.operands[-1])
                value_5 = value_4 == 7
                if value_5:
                    value_7 = local_t2p_l10983_d88ef2dfbf_1.get()
                    _stmt_stack[-1].append(value_7)
                    value_8 = _storage._copy_722c8d56560652(value_7, False)
                    _stmt_stack[-1].append(value_8)
                    value_6 = value_8
                else:
                    value_9 = state.global_t2p_rt_core_ts_objectPrototype_16414____7e3378045c.get()
                    _stmt_stack[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _stmt_stack[-1].append(value_10)
                    value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_10)
                    _stmt_stack[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _stmt_stack[-1].append(value_12)
                    value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_5183____f3245b70a8(0, ())
                    _stmt_stack[-1].append(value_13)
                    value_14 = _Cell(value_13)
                    _stmt_stack[-1].append(value_14)
                    value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_newObject_16848____012781e5c2(state, value_12, value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _stmt_stack[-1].append(value_16)
                    value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsObjectValue_16231____fcb02fb345(state, value_16)
                    _stmt_stack[-1].append(value_17)
                    value_6 = value_17
                local_t2p_l10984_b870bac4aa_17 = value_6
                _roots.scopes[-1].append(local_t2p_l10984_b870bac4aa_17)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = _Vector([], 0)
                        local_t2p_l10985_c823ba6d36_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l10985_c823ba6d36_19)
                    value_22 = value_21
                local_t2p_l10986_a4986710dd_22 = value_22
                _roots.scopes[-1].append(local_t2p_l10986_a4986710dd_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l10984_b870bac4aa_17
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("attributeFilter")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l10987_df691f44e2_28 = value_28
                _roots.scopes[-1].append(local_t2p_l10987_df691f44e2_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l10987_df691f44e2_28
                value_31 = _storage._read_tag_722c8d56560652(value_30, _roots.operands[-1])
                value_32 = value_31 != 0
                if value_32:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l10987_df691f44e2_28
                            value_34 = _storage._copy_722c8d56560652(value_33, False)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            local_t2p_l10988_22f1c2ead5_36 = value_36
                            _roots.scopes[-1].append(local_t2p_l10988_22f1c2ead5_36)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_38 = local_t2p_l10988_22f1c2ead5_36
                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(0.0)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_40, value_41)
                            local_t2p_l10989_7aa6245f27_42 = value_42
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_44 = local_t2p_l10989_7aa6245f27_42
                                    value_45 = value_44 >= 0.0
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
                                        value_47 = local_t2p_l10986_a4986710dd_22
                                        if value_47 is None:
                                            raise PortableFault(1, None)
                                        value_48 = value_47.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l10988_22f1c2ead5_36
                                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l10989_7aa6245f27_42
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_51, value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsToString_137241____36ca1ba5b1(state, value_55)
                                        value_57 = value_48.capacity
                                        try:
                                            value_48.cells.append(_Cell(value_56))
                                            value_58 = len(value_48.cells)
                                            value_48.capacity = value_57 if value_58 <= value_57 else max(value_58, max(1, value_57 * 2))
                                            if value_48.capacity != value_57:
                                                value_48.owner = object()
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
                                        value_59 = local_t2p_l10988_22f1c2ead5_36
                                        value_60 = _storage._copy_722c8d56560652(value_59, False)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = local_t2p_l10989_7aa6245f27_42
                                        value_63 = value_62 + 1.0
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_61, value_64)
                                        local_t2p_l10989_7aa6245f27_42 = value_65
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l10984_b870bac4aa_17
                value_67 = _storage._copy_722c8d56560652(value_66, False)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("attributeOldValue")
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l10990_44514f1b53_70 = value_70
                _roots.scopes[-1].append(local_t2p_l10990_44514f1b53_70)
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l10984_b870bac4aa_17
                value_73 = _storage._copy_722c8d56560652(value_72, False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("attributes")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                local_t2p_l10991_ca6faf6bb9_76 = value_76
                _roots.scopes[-1].append(local_t2p_l10991_ca6faf6bb9_76)
            except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l10984_b870bac4aa_17
                value_79 = _storage._copy_722c8d56560652(value_78, False)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("characterData")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l10992_1b67cf6985_82 = value_82
                _roots.scopes[-1].append(local_t2p_l10992_1b67cf6985_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l10984_b870bac4aa_17
                value_85 = _storage._copy_722c8d56560652(value_84, False)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("characterDataOldValue")
                _stmt_stack[-1].append(value_87)
                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l10993_4f67ccdaa4_88 = value_88
                _roots.scopes[-1].append(local_t2p_l10993_4f67ccdaa4_88)
            except (_Return, _Thrown) as _stmt_error:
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
                value_90 = local_t2p_l10984_b870bac4aa_17
                value_91 = _storage._copy_722c8d56560652(value_90, False)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("childList")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95)
                local_t2p_l10994_3ade06e3a3_96 = value_96
            except (_Return, _Thrown) as _stmt_error:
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
                value_98 = local_t2p_l10984_b870bac4aa_17
                value_99 = _storage._copy_722c8d56560652(value_98, False)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("subtree")
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_100, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103)
                local_t2p_l10995_a3a10c0792_104 = value_104
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l10987_df691f44e2_28
                value_107 = _storage._read_tag_722c8d56560652(value_106, None)
                value_108 = value_107 != 0
                local_t2p_l10996_774c0705f7_108 = value_108
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_110 = local_t2p_l10990_44514f1b53_70
                value_111 = _storage._copy_722c8d56560652(value_110, False)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112)
                local_t2p_l10997_cf94b3283d_113 = value_113
            except (_Return, _Thrown) as _stmt_error:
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
                value_115 = local_t2p_l10993_4f67ccdaa4_88
                value_116 = _storage._copy_722c8d56560652(value_115, False)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_117)
                local_t2p_l10998_4d31072661_118 = value_118
            except (_Return, _Thrown) as _stmt_error:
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
                value_120 = local_t2p_l10991_ca6faf6bb9_76
                value_121 = _storage._read_tag_722c8d56560652(value_120, _roots.operands[-1])
                value_122 = value_121 == 0
                if value_122:
                    value_124 = local_t2p_l10996_774c0705f7_108
                    value_125 = value_124
                    if not value_124:
                        value_126 = local_t2p_l10990_44514f1b53_70
                        value_127 = _storage._read_tag_722c8d56560652(value_126, _roots.operands[-1])
                        value_128 = value_127 != 0
                        value_125 = value_128
                    value_123 = value_125
                else:
                    value_129 = local_t2p_l10991_ca6faf6bb9_76
                    value_130 = _storage._copy_722c8d56560652(value_129, False)
                    _stmt_stack[-1].append(value_130)
                    value_131 = _Cell(value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_131)
                    value_123 = value_132
                local_t2p_l10999_54fbb2e947_132 = value_123
            except (_Return, _Thrown) as _stmt_error:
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
                value_134 = local_t2p_l10992_1b67cf6985_82
                value_135 = _storage._read_tag_722c8d56560652(value_134, _roots.operands[-1])
                value_136 = value_135 == 0
                if value_136:
                    value_138 = local_t2p_l10993_4f67ccdaa4_88
                    value_139 = _storage._read_tag_722c8d56560652(value_138, _roots.operands[-1])
                    value_140 = value_139 != 0
                    value_137 = value_140
                else:
                    value_141 = local_t2p_l10992_1b67cf6985_82
                    value_142 = _storage._copy_722c8d56560652(value_141, False)
                    _stmt_stack[-1].append(value_142)
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_143)
                    value_137 = value_144
                local_t2p_l11000_8b9b28fcc3_144 = value_137
            except (_Return, _Thrown) as _stmt_error:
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
                value_146 = local_t2p_l10999_54fbb2e947_132
                value_147 = not (value_146)
                value_148 = value_147
                if value_147:
                    value_149 = local_t2p_l10996_774c0705f7_108
                    value_150 = value_149
                    if not value_149:
                        value_151 = local_t2p_l10997_cf94b3283d_113
                        value_150 = value_151
                    value_148 = value_150
                if value_148:
                    _stmt_stack.append([])
                    try:
                        value_152 = _Cell("MutationObserver attribute options require attributes")
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_152)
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
                value_154 = local_t2p_l11000_8b9b28fcc3_144
                value_155 = not (value_154)
                value_156 = value_155
                if value_155:
                    value_157 = local_t2p_l10998_4d31072661_118
                    value_156 = value_157
                if value_156:
                    _stmt_stack.append([])
                    try:
                        value_158 = _Cell("MutationObserver characterDataOldValue requires characterData")
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_158)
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
                value_160 = local_t2p_l10999_54fbb2e947_132
                value_161 = not (value_160)
                value_162 = value_161
                if value_161:
                    value_163 = local_t2p_l10994_3ade06e3a3_96
                    value_164 = not (value_163)
                    value_162 = value_164
                value_165 = value_162
                if value_162:
                    value_166 = local_t2p_l11000_8b9b28fcc3_144
                    value_167 = not (value_166)
                    value_165 = value_167
                if value_165:
                    _stmt_stack.append([])
                    try:
                        value_168 = _Cell("MutationObserver requires at least one mutation type")
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_168)
                        _stmt_stack[-1].append(value_169)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_170 = local_t2p_l10982_feb2082898_0.get()
                        value_171 = local_t2p_l10995_a3a10c0792_104
                        value_172 = local_t2p_l10994_3ade06e3a3_96
                        value_173 = local_t2p_l10999_54fbb2e947_132
                        value_174 = local_t2p_l11000_8b9b28fcc3_144
                        value_175 = local_t2p_l10997_cf94b3283d_113
                        value_176 = local_t2p_l10998_4d31072661_118
                        value_177 = local_t2p_l10996_774c0705f7_108
                        value_178 = local_t2p_l10986_a4986710dd_22
                        with _roots.heap.scope_context:
                            try:
                                value_179 = _Vector([], 0)
                                local_t2p_l11001_e16a07c699_179 = _roots.bind(_Cell(value_179))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_181 = _roots.keep(local_t2p_l11001_e16a07c699_179)
                            value_182 = value_181
                        value_183 = _roots.keep(unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_Registr_be83fa9eb5(value_170, value_171, value_172, value_173, value_174, value_175, value_176, value_177, value_178, value_182))
                        local_t2p_l11002_0d93c3f0f6_183 = _roots.bind(_Cell(value_183))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_185 = _roots.keep(local_t2p_l11002_0d93c3f0f6_183)
                    value_186 = value_185
                _roots.operands[0].append(value_186)
                return value_186
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8 = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8(state, local_t2p_l11284_4254a5945a_0, local_t2p_l11285_12c6967836_1):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_744e4585d8 = True
    with state._heap.frame(state, (local_t2p_l11284_4254a5945a_0, local_t2p_l11285_12c6967836_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("Failed to construct 'DOMParser': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsThrowTypeError_115169___4685f82cee(state, value_3)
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a(state, local_t2p_l11389_f302b34305_0, local_t2p_l11390_1054ea532e_1, local_t2p_l11391_4eb241701c_2, local_t2p_l11392_a8c815d5b4_3, local_t2p_l11393_5d6b76da4d_4, local_t2p_l11394_5740f02bd3_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a, unit_51fda80c043a, unit_557cc4ea44b0, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_0bdb1a178a = True
    with state._heap.frame(state, (local_t2p_l11389_f302b34305_0, local_t2p_l11390_1054ea532e_1, local_t2p_l11391_4eb241701c_2, local_t2p_l11392_a8c815d5b4_3, local_t2p_l11393_5d6b76da4d_4, local_t2p_l11394_5740f02bd3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11389_f302b34305_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11393_5d6b76da4d_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _storage._copy_722c8d56560652(value_9, False)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Element")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__caaefd13e1(state, value_8, value_11, value_12)
                local_t2p_l11395_c35cafbe58_13 = value_13
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l11391_4eb241701c_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l11394_5740f02bd3_5.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_20 = value_15.invoke(value_19)
                local_t2p_l11396_16c368f32d_20 = value_20
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l11390_1054ea532e_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l11395_c35cafbe58_13
                value_24 = local_t2p_l11392_a8c815d5b4_3.get()
                value_25 = value_24 == 2.0
                if value_25:
                    value_26 = 1.0
                else:
                    value_26 = 2.0
                value_27 = local_t2p_l11392_a8c815d5b4_3.get()
                value_28 = value_27 == 2.0
                if value_28:
                    value_30 = local_t2p_l11396_16c368f32d_20
                    value_29 = value_30
                else:
                    value_29 = 0.0
                value_31 = local_t2p_l11392_a8c815d5b4_3.get()
                value_32 = value_31 == 3.0
                if value_32:
                    value_34 = local_t2p_l11396_16c368f32d_20
                    value_33 = value_34
                else:
                    value_33 = 0.0
                if value_22 is None:
                    raise PortableFault(1, None)
                value_35 = value_22.invoke(value_23, value_26, value_29, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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
