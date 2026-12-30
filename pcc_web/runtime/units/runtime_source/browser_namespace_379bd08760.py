# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663665363136643635373337303631363336353566373437335f733461373335313735363136633639363636393635363434653631366436353566333333323339"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_prefix_e7a2e8b216(self):
        return self._cell(0)

    @property
    def _slot_local_25bf8e1a23(self):
        return self._cell(1)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(2)

class Type_t2p_rt_browser_namespace_ts_XmlInput_265_ff75973086(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663665363136643635373337303631363336353566373437335f733538366436633439366537303735373435663332333633353335"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_units_c981a30c0e(self):
        return self._cell(0)

    @property
    def _slot_at_b1d6b91b67(self):
        return self._cell(1)

_linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91 = False
def fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91(state, local_t2p_l5738_f0dcab4d95_0):
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91"
    global _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91 = True
    with state._heap.frame(state, (local_t2p_l5738_f0dcab4d95_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l5738_f0dcab4d95_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l5739_51adb641c6_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l5739_51adb641c6_5)
                    value_8 = value_7
                local_t2p_l5740_f5dbb64aad_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5740_f5dbb64aad_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l5740_f5dbb64aad_8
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
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", "The qualified name provided is empty.")
                                local_t2p_l5741_0337e70838_16 = _roots.bind(_Cell(value_16))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_18 = _roots.keep(local_t2p_l5741_0337e70838_16)
                            value_19 = value_18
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
            try:
                value_20 = -(1.0)
                local_t2p_l5742_3f504e3ccd_20 = value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5743_a9cd2ae16d_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_23 = local_t2p_l5743_a9cd2ae16d_21
                            value_24 = local_t2p_l5740_f5dbb64aad_8
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = len(value_25.cells)
                            value_27 = int(value_26) & ((1 << 64) - 1)
                            value_28 = float(value_27)
                            value_29 = value_23 < value_28
                            value_30 = value_29
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_30:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l5740_f5dbb64aad_8
                                if value_31 is None:
                                    raise PortableFault(1, None)
                                value_32 = value_31.get()
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l5743_a9cd2ae16d_21
                                value_34 = value_33
                                if math.isnan(value_34):
                                    value_34 = 0
                                elif math.isinf(value_34):
                                    value_34 = ((1 << 64) - 1) if value_34 > 0 else 0
                                else:
                                    value_34 = int(value_34)
                                value_35 = int(value_34) & ((1 << 64) - 1)
                                if value_35 < 0 or value_35 >= len(value_32.cells):
                                    raise PortableFault(1, None)
                                value_36 = value_32.cells[value_35].get()
                                value_37 = value_36 > 127.0
                                if value_37:
                                    _stmt_stack.append([])
                                    try:
                                        value_38 = _Cell("t2p: non-ASCII qualified-name validation needs its native profile")
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_38)
                                        _stmt_stack[-1].append(value_39)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        def value_40():
                                            nonlocal local_t2p_l5742_3f504e3ccd_20, local_t2p_l5743_a9cd2ae16d_21
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_41 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", "")
                                                    local_t2p_l5744_ecfc73103d_41 = _roots.bind(_Cell(value_41))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_43 = _roots.keep(local_t2p_l5744_ecfc73103d_41)
                                                value_44 = value_43
                                            return value_44
                                        value_45 = _roots.keep(value_40())
                                        _roots.operands[0].append(value_45)
                                        return value_45
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                value_46 = local_t2p_l5740_f5dbb64aad_8
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l5743_a9cd2ae16d_21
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
                                value_52 = value_51 == 58.0
                                if value_52:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l5742_3f504e3ccd_20
                                        value_54 = value_53 >= 0.0
                                        if value_54:
                                            def value_55():
                                                nonlocal local_t2p_l5742_3f504e3ccd_20, local_t2p_l5743_a9cd2ae16d_21
                                                _stmt_stack.append([])
                                                try:
                                                    value_56 = _Cell("t2p: multiple-colon qualified names need the original provider protocol")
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
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_58 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", "")
                                                            local_t2p_l5745_4b2f2a94e5_58 = _roots.bind(_Cell(value_58))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_60 = _roots.keep(local_t2p_l5745_4b2f2a94e5_58)
                                                        value_61 = value_60
                                                    _roots.operands[0].append(value_61)
                                                    return (value_61,)
                                            _forwarded = value_55()
                                            if _forwarded is not None:
                                                return _forwarded[0]
                                        else:
                                            pass
                                    try:
                                        value_62 = local_t2p_l5743_a9cd2ae16d_21
                                        local_t2p_l5742_3f504e3ccd_20 = value_62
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
                                value_63 = local_t2p_l5743_a9cd2ae16d_21
                                value_64 = value_63 + 1.0
                                local_t2p_l5743_a9cd2ae16d_21 = value_64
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
                value_65 = local_t2p_l5742_3f504e3ccd_20
                value_66 = value_65 == 0.0
                if value_66:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_67 = local_t2p_l5738_f0dcab4d95_0.get()
                                value_68 = "The qualified name provided ('" + value_67
                                value_69 = value_68 + "') has an empty namespace prefix."
                                value_70 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", value_69)
                                local_t2p_l5746_6706de4d75_70 = _roots.bind(_Cell(value_70))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_72 = _roots.keep(local_t2p_l5746_6706de4d75_70)
                            value_73 = value_72
                        _roots.operands[0].append(value_73)
                        return value_73
                    except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l5742_3f504e3ccd_20
                value_75 = local_t2p_l5740_f5dbb64aad_8
                if value_75 is None:
                    raise PortableFault(1, None)
                value_76 = value_75.get()
                _stmt_stack[-1].append(value_76)
                value_77 = len(value_76.cells)
                value_78 = int(value_77) & ((1 << 64) - 1)
                value_79 = float(value_78)
                value_80 = value_79 - 1.0
                value_81 = value_74 == value_80
                if value_81:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_82 = local_t2p_l5738_f0dcab4d95_0.get()
                                value_83 = "The qualified name provided ('" + value_82
                                value_84 = value_83 + "') has an empty local name."
                                value_85 = Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", value_84)
                                local_t2p_l5747_1f31c7af2b_85 = _roots.bind(_Cell(value_85))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_87 = _roots.keep(local_t2p_l5747_1f31c7af2b_85)
                            value_88 = value_87
                        _roots.operands[0].append(value_88)
                        return value_88
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l5748_df63b3a8d4_88 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_90 = local_t2p_l5748_df63b3a8d4_88
                            value_91 = local_t2p_l5740_f5dbb64aad_8
                            if value_91 is None:
                                raise PortableFault(1, None)
                            value_92 = value_91.get()
                            value_93 = len(value_92.cells)
                            value_94 = int(value_93) & ((1 << 64) - 1)
                            value_95 = float(value_94)
                            value_96 = value_90 < value_95
                            value_97 = value_96
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_97:
                            break
                        try:
                            try:
                                value_98 = local_t2p_l5740_f5dbb64aad_8
                                if value_98 is None:
                                    raise PortableFault(1, None)
                                value_99 = value_98.get()
                                value_100 = local_t2p_l5748_df63b3a8d4_88
                                value_101 = value_100
                                if math.isnan(value_101):
                                    value_101 = 0
                                elif math.isinf(value_101):
                                    value_101 = ((1 << 64) - 1) if value_101 > 0 else 0
                                else:
                                    value_101 = int(value_101)
                                value_102 = int(value_101) & ((1 << 64) - 1)
                                if value_102 < 0 or value_102 >= len(value_99.cells):
                                    raise PortableFault(1, None)
                                value_103 = value_99.cells[value_102].get()
                                local_t2p_l5749_4780941a9f_103 = value_103
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_105 = local_t2p_l5748_df63b3a8d4_88
                                value_106 = value_105 == 0.0
                                value_107 = value_106
                                if not value_106:
                                    value_108 = local_t2p_l5748_df63b3a8d4_88
                                    value_109 = local_t2p_l5742_3f504e3ccd_20
                                    value_110 = value_109 + 1.0
                                    value_111 = value_108 == value_110
                                    value_107 = value_111
                                local_t2p_l5750_110173c404_111 = value_107
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l5749_4780941a9f_103
                                value_114 = value_113 == 58.0
                                if value_114:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_115 = local_t2p_l5749_4780941a9f_103
                                value_116 = value_115 == 95.0
                                value_117 = value_116
                                if not value_116:
                                    value_118 = local_t2p_l5749_4780941a9f_103
                                    value_119 = value_118 >= 65.0
                                    value_120 = value_119
                                    if value_119:
                                        value_121 = local_t2p_l5749_4780941a9f_103
                                        value_122 = value_121 <= 90.0
                                        value_120 = value_122
                                    value_117 = value_120
                                value_123 = value_117
                                if not value_117:
                                    value_124 = local_t2p_l5749_4780941a9f_103
                                    value_125 = value_124 >= 97.0
                                    value_126 = value_125
                                    if value_125:
                                        value_127 = local_t2p_l5749_4780941a9f_103
                                        value_128 = value_127 <= 122.0
                                        value_126 = value_128
                                    value_123 = value_126
                                if value_123:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                value_129 = local_t2p_l5750_110173c404_111
                                value_130 = not (value_129)
                                value_131 = value_130
                                if value_130:
                                    value_132 = local_t2p_l5749_4780941a9f_103
                                    value_133 = value_132 == 45.0
                                    value_134 = value_133
                                    if not value_133:
                                        value_135 = local_t2p_l5749_4780941a9f_103
                                        value_136 = value_135 == 46.0
                                        value_134 = value_136
                                    value_137 = value_134
                                    if not value_134:
                                        value_138 = local_t2p_l5749_4780941a9f_103
                                        value_139 = value_138 >= 48.0
                                        value_140 = value_139
                                        if value_139:
                                            value_141 = local_t2p_l5749_4780941a9f_103
                                            value_142 = value_141 <= 57.0
                                            value_140 = value_142
                                        value_137 = value_140
                                    value_131 = value_137
                                if value_131:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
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
                                    with _roots.heap.statement_context:
                                        value_143 = local_t2p_l5738_f0dcab4d95_0.get()
                                        value_144 = "The qualified name provided ('" + value_143
                                        value_145 = value_144 + "') contains the invalid character '"
                                        value_146 = local_t2p_l5740_f5dbb64aad_8
                                        if value_146 is None:
                                            raise PortableFault(1, None)
                                        value_147 = value_146.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l5748_df63b3a8d4_88
                                        value_149 = value_148
                                        if math.isnan(value_149):
                                            value_149 = 0
                                        elif math.isinf(value_149):
                                            value_149 = ((1 << 64) - 1) if value_149 > 0 else 0
                                        else:
                                            value_149 = int(value_149)
                                        value_150 = int(value_149) & ((1 << 64) - 1)
                                        value_151 = local_t2p_l5748_df63b3a8d4_88
                                        value_152 = value_151 + 1.0
                                        value_153 = value_152
                                        if math.isnan(value_153):
                                            value_153 = 0
                                        elif math.isinf(value_153):
                                            value_153 = ((1 << 64) - 1) if value_153 > 0 else 0
                                        else:
                                            value_153 = int(value_153)
                                        value_154 = int(value_153) & ((1 << 64) - 1)
                                        if value_150 < 0 or value_154 < value_150 or value_154 > len(value_147.cells):
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_155 = _roots.keep(bytearray())
                                        for value_156 in range(value_150, value_154):
                                            value_157 = _roots.keep(value_147.cells[value_156].get())
                                            if not (0 <= value_157 <= 65535) or int(value_157) != value_157:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_158 = int(value_157)
                                            value_155.append(value_158 & 255)
                                            value_155.append(value_158 >> 8)
                                        try:
                                            value_159 = value_155.decode('utf-16-le')
                                        except UnicodeDecodeError:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_160 = value_145 + value_159
                                        value_161 = value_160 + "'."
                                        value_162 = _roots.keep(Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7("", "", value_161))
                                        local_t2p_l5751_6b94027237_162 = _roots.bind(_Cell(value_162))
                                    value_164 = _roots.keep(local_t2p_l5751_6b94027237_162)
                                    value_165 = value_164
                                _roots.operands[0].append(value_165)
                                return value_165
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_166 = local_t2p_l5748_df63b3a8d4_88
                                value_167 = value_166 + 1.0
                                local_t2p_l5748_df63b3a8d4_88 = value_167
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
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l5742_3f504e3ccd_20
                        value_169 = value_168 < 0.0
                        if value_169:
                            value_170 = ""
                        else:
                            value_171 = local_t2p_l5740_f5dbb64aad_8
                            if value_171 is None:
                                raise PortableFault(1, None)
                            value_172 = value_171.get()
                            _stmt_stack[-1].append(value_172)
                            value_173 = 0.0
                            if math.isnan(value_173):
                                value_173 = 0
                            elif math.isinf(value_173):
                                value_173 = ((1 << 64) - 1) if value_173 > 0 else 0
                            else:
                                value_173 = int(value_173)
                            value_174 = int(value_173) & ((1 << 64) - 1)
                            value_175 = local_t2p_l5742_3f504e3ccd_20
                            value_176 = value_175
                            if math.isnan(value_176):
                                value_176 = 0
                            elif math.isinf(value_176):
                                value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                            else:
                                value_176 = int(value_176)
                            value_177 = int(value_176) & ((1 << 64) - 1)
                            if value_174 < 0 or value_177 < value_174 or value_177 > len(value_172.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_178 = _roots.keep(bytearray())
                            for value_179 in range(value_174, value_177):
                                value_180 = _roots.keep(value_172.cells[value_179].get())
                                if not (0 <= value_180 <= 65535) or int(value_180) != value_180:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_181 = int(value_180)
                                value_178.append(value_181 & 255)
                                value_178.append(value_181 >> 8)
                            try:
                                value_182 = value_178.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_170 = value_182
                        value_183 = local_t2p_l5740_f5dbb64aad_8
                        if value_183 is None:
                            raise PortableFault(1, None)
                        value_184 = value_183.get()
                        _stmt_stack[-1].append(value_184)
                        value_185 = local_t2p_l5742_3f504e3ccd_20
                        value_186 = value_185 + 1.0
                        value_187 = value_186
                        if math.isnan(value_187):
                            value_187 = 0
                        elif math.isinf(value_187):
                            value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                        else:
                            value_187 = int(value_187)
                        value_188 = int(value_187) & ((1 << 64) - 1)
                        value_189 = local_t2p_l5740_f5dbb64aad_8
                        if value_189 is None:
                            raise PortableFault(1, None)
                        value_190 = value_189.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = len(value_190.cells)
                        value_192 = int(value_191) & ((1 << 64) - 1)
                        value_193 = float(value_192)
                        value_194 = value_193
                        if math.isnan(value_194):
                            value_194 = 0
                        elif math.isinf(value_194):
                            value_194 = ((1 << 64) - 1) if value_194 > 0 else 0
                        else:
                            value_194 = int(value_194)
                        value_195 = int(value_194) & ((1 << 64) - 1)
                        if value_188 < 0 or value_195 < value_188 or value_195 > len(value_184.cells):
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_196 = _roots.keep(bytearray())
                        for value_197 in range(value_188, value_195):
                            value_198 = _roots.keep(value_184.cells[value_197].get())
                            if not (0 <= value_198 <= 65535) or int(value_198) != value_198:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_199 = int(value_198)
                            value_196.append(value_199 & 255)
                            value_196.append(value_199 >> 8)
                        try:
                            value_200 = value_196.decode('utf-16-le')
                        except UnicodeDecodeError:
                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                        value_201 = _roots.keep(Type_t2p_rt_browser_namespace_ts_JsQualifiedN_66657989a7(value_170, value_200, ""))
                        local_t2p_l5752_1ada5e527c_201 = _roots.bind(_Cell(value_201))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_203 = _roots.keep(local_t2p_l5752_1ada5e527c_201)
                    value_204 = value_203
                _roots.operands[0].append(value_204)
                return value_204
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_browser_namespace_ts_jsBrowserNam_0e77d5e869(state, local_t2p_l5753_a01cfa927a_0, local_t2p_l5754_56a8886f13_1, local_t2p_l5755_4b8cb55860_2) -> bool:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserNam_0e77d5e869"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = local_t2p_l5754_56a8886f13_1.get()
            value_5 = value_4 != ""
            value_6 = value_5
            if value_5:
                value_7 = local_t2p_l5753_a01cfa927a_0.get()
                value_8 = value_7 == ""
                value_6 = value_8
            value_9 = value_6
            if not value_6:
                value_10 = local_t2p_l5754_56a8886f13_1.get()
                value_11 = value_10 == "xml"
                value_12 = value_11
                if value_11:
                    value_13 = local_t2p_l5753_a01cfa927a_0.get()
                    value_14 = value_13 != "http://www.w3.org/XML/1998/namespace"
                    value_12 = value_14
                value_9 = value_12
            value_15 = value_9
            if not value_9:
                value_16 = local_t2p_l5754_56a8886f13_1.get()
                value_17 = value_16 == "xmlns"
                value_18 = value_17
                if not value_17:
                    value_19 = local_t2p_l5755_4b8cb55860_2.get()
                    value_20 = value_19 == "xmlns"
                    value_18 = value_20
                value_21 = value_18
                if value_18:
                    value_22 = local_t2p_l5753_a01cfa927a_0.get()
                    value_23 = value_22 != "http://www.w3.org/2000/xmlns/"
                    value_21 = value_23
                value_15 = value_21
            value_24 = value_15
            if not value_15:
                value_25 = local_t2p_l5753_a01cfa927a_0.get()
                value_26 = value_25 == "http://www.w3.org/2000/xmlns/"
                value_27 = value_26
                if value_26:
                    value_28 = local_t2p_l5754_56a8886f13_1.get()
                    value_29 = value_28 != "xmlns"
                    value_27 = value_29
                value_30 = value_27
                if value_27:
                    value_31 = local_t2p_l5755_4b8cb55860_2.get()
                    value_32 = value_31 != "xmlns"
                    value_30 = value_32
                value_24 = value_30
            value_33 = not (value_24)
            _leaf_result = value_33
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5753_a01cfa927a_0, local_t2p_l5754_56a8886f13_1, local_t2p_l5755_4b8cb55860_2, _leaf_result))

def fn_t2p_rt_browser_namespace_ts_jsBrowserPre_c3531421ef(state, local_t2p_l5756_2089249adb_0, local_t2p_l5757_283305575d_1) -> str:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsBrowserPre_c3531421ef"
    with state._heap.frame(state, (local_t2p_l5756_2089249adb_0, local_t2p_l5757_283305575d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l5756_2089249adb_0.get()
                value_4 = local_t2p_l5757_283305575d_1.get()
                value_5 = value_3 == value_4
                if value_5:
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
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l5756_2089249adb_0.get()
                        value_7 = value_6.encode('utf-16-le')
                        def value_8(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_9 = value_8(value_7)
                        local_t2p_l5758_85d6f60ce0_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = _roots.keep(local_t2p_l5758_85d6f60ce0_9)
                    value_12 = value_11
                local_t2p_l5759_c58c56e003_12 = value_12
                _roots.scopes[-1].append(local_t2p_l5759_c58c56e003_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l5757_283305575d_1.get()
                        value_15 = value_14.encode('utf-16-le')
                        def value_16(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_17 = value_16(value_15)
                        local_t2p_l5760_d12f671403_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l5760_d12f671403_17)
                    value_20 = value_19
                local_t2p_l5761_d92220fc2a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l5761_d92220fc2a_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l5759_c58c56e003_12
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _stmt_stack[-1].append(value_23)
                value_24 = 0.0
                if math.isnan(value_24):
                    value_24 = 0
                elif math.isinf(value_24):
                    value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                else:
                    value_24 = int(value_24)
                value_25 = int(value_24) & ((1 << 64) - 1)
                value_26 = local_t2p_l5759_c58c56e003_12
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                _stmt_stack[-1].append(value_27)
                value_28 = len(value_27.cells)
                value_29 = int(value_28) & ((1 << 64) - 1)
                value_30 = float(value_29)
                value_31 = local_t2p_l5761_d92220fc2a_20
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _stmt_stack[-1].append(value_32)
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_30 - value_35
                value_37 = value_36 - 1.0
                value_38 = value_37
                if math.isnan(value_38):
                    value_38 = 0
                elif math.isinf(value_38):
                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                else:
                    value_38 = int(value_38)
                value_39 = int(value_38) & ((1 << 64) - 1)
                if value_25 < 0 or value_39 < value_25 or value_39 > len(value_23.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_40 = _roots.keep(bytearray())
                for value_41 in range(value_25, value_39):
                    value_42 = _roots.keep(value_23.cells[value_41].get())
                    if not (0 <= value_42 <= 65535) or int(value_42) != value_42:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_43 = int(value_42)
                    value_40.append(value_43 & 255)
                    value_40.append(value_43 >> 8)
                try:
                    value_44 = value_40.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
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

def fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f(state, local_t2p_l5762_d479b51dc4_0) -> bool:
    "Generated function: fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l5762_d479b51dc4_0.get()
            value_3 = value_2 == 32.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l5762_d479b51dc4_0.get()
                value_6 = value_5 == 9.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l5762_d479b51dc4_0.get()
                value_9 = value_8 == 10.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l5762_d479b51dc4_0.get()
                value_12 = value_11 == 13.0
                value_10 = value_12
            _leaf_result = value_10
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5762_d479b51dc4_0, _leaf_result))

def fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, local_t2p_l5763_69e50b1bc0_0) -> None:
    "Generated function: fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b"
    with state._heap.frame(state, (local_t2p_l5763_69e50b1bc0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                while True:
                    _stmt_stack.append([])
                    try:
                        value_2 = local_t2p_l5763_69e50b1bc0_0.get()
                        _stmt_stack[-1].append(value_2)
                        if value_2 is None:
                            raise PortableFault(1, None)
                        value_3 = value_2.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                        value_5 = local_t2p_l5763_69e50b1bc0_0.get()
                        _stmt_stack[-1].append(value_5)
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = len(value_8.cells)
                        value_10 = int(value_9) & ((1 << 64) - 1)
                        value_11 = float(value_10)
                        value_12 = value_4 < value_11
                        value_13 = value_12
                        if value_12:
                            value_14 = local_t2p_l5763_69e50b1bc0_0.get()
                            _stmt_stack[-1].append(value_14)
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                            _stmt_stack[-1].append(value_16)
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l5763_69e50b1bc0_0.get()
                            _stmt_stack[-1].append(value_18)
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            _stmt_stack[-1].append(value_19)
                            value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                            value_21 = value_20
                            if math.isnan(value_21):
                                value_21 = 0
                            elif math.isinf(value_21):
                                value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                            else:
                                value_21 = int(value_21)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            if value_22 < 0 or value_22 >= len(value_17.cells):
                                raise PortableFault(1, None)
                            value_23 = value_17.cells[value_22].get()
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f(state, value_24)
                            value_13 = value_25
                        value_26 = value_13
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_26:
                        break
                    try:
                        try:
                            value_27 = None
                            try:
                                value_29 = local_t2p_l5763_69e50b1bc0_0.get()
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_28 = value_30
                            except PortableFault as value_31:
                                value_27 = value_31
                                value_28 = None
                            value_32 = local_t2p_l5763_69e50b1bc0_0.get()
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                            value_35 = value_34 + 1.0
                            if value_27 is not None:
                                raise value_27
                            value_28._cell(1).value = value_35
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
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a = False
def fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state) -> None:
    "Generated function: fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a"
    global _linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: SVG XML needs its original parser error or unsupported syntax protocol")
                _stmt_stack[-1].append(value_1)
                value_2 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_1)
                _stmt_stack[-1].append(value_2)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, local_t2p_l5764_316d0e78a5_0) -> str:
    "Generated function: fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20"
    with state._heap.frame(state, (local_t2p_l5764_316d0e78a5_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l5764_316d0e78a5_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                local_t2p_l5765_b295074edf_4 = value_4
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                while True:
                    try:
                        value_6 = local_t2p_l5764_316d0e78a5_0.get()
                        if value_6 is None:
                            raise PortableFault(1, None)
                        value_7 = value_6.get()
                        value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                        value_9 = local_t2p_l5764_316d0e78a5_0.get()
                        if value_9 is None:
                            raise PortableFault(1, None)
                        value_10 = value_9.get()
                        value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                        if value_11 is None:
                            raise PortableFault(1, None)
                        value_12 = value_11.get()
                        value_13 = len(value_12.cells)
                        value_14 = int(value_13) & ((1 << 64) - 1)
                        value_15 = float(value_14)
                        value_16 = value_8 < value_15
                        value_17 = value_16
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_17:
                        break
                    try:
                        try:
                            value_18 = local_t2p_l5764_316d0e78a5_0.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = local_t2p_l5764_316d0e78a5_0.get()
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                            value_25 = value_24
                            if math.isnan(value_25):
                                value_25 = 0
                            elif math.isinf(value_25):
                                value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                            else:
                                value_25 = int(value_25)
                            value_26 = int(value_25) & ((1 << 64) - 1)
                            if value_26 < 0 or value_26 >= len(value_21.cells):
                                raise PortableFault(1, None)
                            value_27 = value_21.cells[value_26].get()
                            local_t2p_l5766_cc3715398d_27 = value_27
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l5766_cc3715398d_27
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = fn_t2p_rt_browser_namespace_ts_xmlSpace_270_13e47f5b6f(state, value_30)
                            value_32 = value_31
                            if not value_31:
                                value_33 = local_t2p_l5766_cc3715398d_27
                                value_34 = value_33 == 47.0
                                value_32 = value_34
                            value_35 = value_32
                            if not value_32:
                                value_36 = local_t2p_l5766_cc3715398d_27
                                value_37 = value_36 == 62.0
                                value_35 = value_37
                            value_38 = value_35
                            if not value_35:
                                value_39 = local_t2p_l5766_cc3715398d_27
                                value_40 = value_39 == 61.0
                                value_38 = value_40
                            if value_38:
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_41 = None
                            try:
                                value_43 = local_t2p_l5764_316d0e78a5_0.get()
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                value_42 = value_44
                            except PortableFault as value_45:
                                value_41 = value_45
                                value_42 = None
                            value_46 = local_t2p_l5764_316d0e78a5_0.get()
                            if value_46 is None:
                                raise PortableFault(1, None)
                            value_47 = value_46.get()
                            value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                            value_49 = value_48 + 1.0
                            if value_41 is not None:
                                raise value_41
                            value_42._cell(1).value = value_49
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l5764_316d0e78a5_0.get()
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[0].get() if value_51._addressed & (1 << 0) else value_51._fields[0])
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l5765_b295074edf_4
                value_55 = value_54
                if math.isnan(value_55):
                    value_55 = 0
                elif math.isinf(value_55):
                    value_55 = ((1 << 64) - 1) if value_55 > 0 else 0
                else:
                    value_55 = int(value_55)
                value_56 = int(value_55) & ((1 << 64) - 1)
                value_57 = local_t2p_l5764_316d0e78a5_0.get()
                _stmt_stack[-1].append(value_57)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _stmt_stack[-1].append(value_58)
                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                value_60 = value_59
                if math.isnan(value_60):
                    value_60 = 0
                elif math.isinf(value_60):
                    value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                else:
                    value_60 = int(value_60)
                value_61 = int(value_60) & ((1 << 64) - 1)
                if value_56 < 0 or value_61 < value_56 or value_61 > len(value_53.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_62 = _roots.keep(bytearray())
                for value_63 in range(value_56, value_61):
                    value_64 = _roots.keep(value_53.cells[value_63].get())
                    if not (0 <= value_64 <= 65535) or int(value_64) != value_64:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_65 = int(value_64)
                    value_62.append(value_65 & 255)
                    value_62.append(value_65 >> 8)
                try:
                    value_66 = value_62.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l5767_e4ad6c7f9b_66 = value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l5767_e4ad6c7f9b_66
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = fn_t2p_rt_browser_namespace_ts_jsBrowserQua_5ba8bf4a91(state, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l5768_0c1fd50408_70 = value_70
                _roots.scopes[-1].append(local_t2p_l5768_0c1fd50408_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l5768_0c1fd50408_70
                if value_72 is None:
                    raise PortableFault(1, None)
                value_73 = value_72.get()
                _stmt_stack[-1].append(value_73)
                value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                value_75 = value_74 != ""
                value_76 = value_75
                if not value_75:
                    value_77 = local_t2p_l5768_0c1fd50408_70
                    if value_77 is None:
                        raise PortableFault(1, None)
                    value_78 = value_77.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                    value_80 = value_79 != ""
                    value_76 = value_80
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_81 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_82 = local_t2p_l5767_e4ad6c7f9b_66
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

def fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56(state, local_t2p_l5769_66696daa0d_0, local_t2p_l5770_8634c7357c_1) -> str:
    "Generated function: fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56"
    with state._heap.frame(state, (local_t2p_l5769_66696daa0d_0, local_t2p_l5770_8634c7357c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_3 = local_t2p_l5769_66696daa0d_0.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                local_t2p_l5771_1d1e51aea6_5 = value_5
                _roots.scopes[-1].append(local_t2p_l5771_1d1e51aea6_5)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l5769_66696daa0d_0.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                local_t2p_l5772_3e1735670c_9 = value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l5773_38ba8efb08_10 = ""
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_12 = local_t2p_l5769_66696daa0d_0.get()
                        if value_12 is None:
                            raise PortableFault(1, None)
                        value_13 = value_12.get()
                        value_14 = (value_13._fields[1].get() if value_13._addressed & (1 << 1) else value_13._fields[1])
                        value_15 = local_t2p_l5771_1d1e51aea6_5
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = len(value_16.cells)
                        value_18 = int(value_17) & ((1 << 64) - 1)
                        value_19 = float(value_18)
                        value_20 = value_14 < value_19
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l5771_1d1e51aea6_5
                            if value_22 is None:
                                raise PortableFault(1, None)
                            value_23 = value_22.get()
                            value_24 = local_t2p_l5769_66696daa0d_0.get()
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                            value_27 = value_26
                            if math.isnan(value_27):
                                value_27 = 0
                            elif math.isinf(value_27):
                                value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                            else:
                                value_27 = int(value_27)
                            value_28 = int(value_27) & ((1 << 64) - 1)
                            if value_28 < 0 or value_28 >= len(value_23.cells):
                                raise PortableFault(1, None)
                            value_29 = value_23.cells[value_28].get()
                            value_30 = local_t2p_l5770_8634c7357c_1.get()
                            value_31 = value_29 != value_30
                            value_21 = value_31
                        value_32 = value_21
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_32:
                        break
                    try:
                        try:
                            value_33 = local_t2p_l5771_1d1e51aea6_5
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = local_t2p_l5769_66696daa0d_0.get()
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                            value_38 = value_37
                            if math.isnan(value_38):
                                value_38 = 0
                            elif math.isinf(value_38):
                                value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                            else:
                                value_38 = int(value_38)
                            value_39 = int(value_38) & ((1 << 64) - 1)
                            if value_39 < 0 or value_39 >= len(value_34.cells):
                                raise PortableFault(1, None)
                            value_40 = value_34.cells[value_39].get()
                            local_t2p_l5774_c90e7d247d_40 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l5774_c90e7d247d_40
                            value_43 = value_42 == 60.0
                            value_44 = value_43
                            if not value_43:
                                value_45 = local_t2p_l5774_c90e7d247d_40
                                value_46 = value_45 == 0.0
                                value_44 = value_46
                            if value_44:
                                _stmt_stack.append([])
                                try:
                                    value_47 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_48 = local_t2p_l5774_c90e7d247d_40
                            value_49 = value_48 != 38.0
                            value_50 = value_49
                            if value_49:
                                value_51 = local_t2p_l5774_c90e7d247d_40
                                value_52 = value_51 != 13.0
                                value_50 = value_52
                            value_53 = value_50
                            if value_50:
                                value_54 = local_t2p_l5770_8634c7357c_1.get()
                                value_55 = value_54 == 60.0
                                value_56 = value_55
                                if not value_55:
                                    value_57 = local_t2p_l5774_c90e7d247d_40
                                    value_58 = value_57 != 9.0
                                    value_59 = value_58
                                    if value_58:
                                        value_60 = local_t2p_l5774_c90e7d247d_40
                                        value_61 = value_60 != 10.0
                                        value_59 = value_61
                                    value_56 = value_59
                                value_53 = value_56
                            if value_53:
                                try:
                                    value_62 = None
                                    try:
                                        value_64 = local_t2p_l5769_66696daa0d_0.get()
                                        if value_64 is None:
                                            raise PortableFault(1, None)
                                        value_65 = value_64.get()
                                        value_63 = value_65
                                    except PortableFault as value_66:
                                        value_62 = value_66
                                        value_63 = None
                                    value_67 = local_t2p_l5769_66696daa0d_0.get()
                                    if value_67 is None:
                                        raise PortableFault(1, None)
                                    value_68 = value_67.get()
                                    value_69 = (value_68._fields[1].get() if value_68._addressed & (1 << 1) else value_68._fields[1])
                                    value_70 = value_69 + 1.0
                                    if value_62 is not None:
                                        raise value_62
                                    value_63._cell(1).value = value_70
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                            value_71 = local_t2p_l5773_38ba8efb08_10
                            value_72 = local_t2p_l5771_1d1e51aea6_5
                            if value_72 is None:
                                raise PortableFault(1, None)
                            value_73 = value_72.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l5772_3e1735670c_9
                            value_75 = value_74
                            if math.isnan(value_75):
                                value_75 = 0
                            elif math.isinf(value_75):
                                value_75 = ((1 << 64) - 1) if value_75 > 0 else 0
                            else:
                                value_75 = int(value_75)
                            value_76 = int(value_75) & ((1 << 64) - 1)
                            value_77 = local_t2p_l5769_66696daa0d_0.get()
                            _stmt_stack[-1].append(value_77)
                            if value_77 is None:
                                raise PortableFault(1, None)
                            value_78 = value_77.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = (value_78._fields[1].get() if value_78._addressed & (1 << 1) else value_78._fields[1])
                            value_80 = value_79
                            if math.isnan(value_80):
                                value_80 = 0
                            elif math.isinf(value_80):
                                value_80 = ((1 << 64) - 1) if value_80 > 0 else 0
                            else:
                                value_80 = int(value_80)
                            value_81 = int(value_80) & ((1 << 64) - 1)
                            if value_76 < 0 or value_81 < value_76 or value_81 > len(value_73.cells):
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_82 = _roots.keep(bytearray())
                            for value_83 in range(value_76, value_81):
                                value_84 = _roots.keep(value_73.cells[value_83].get())
                                if not (0 <= value_84 <= 65535) or int(value_84) != value_84:
                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                value_85 = int(value_84)
                                value_82.append(value_85 & 255)
                                value_82.append(value_85 >> 8)
                            try:
                                value_86 = value_82.decode('utf-16-le')
                            except UnicodeDecodeError:
                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                            value_87 = value_71 + value_86
                            local_t2p_l5773_38ba8efb08_10 = value_87
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_88 = None
                            try:
                                value_90 = local_t2p_l5769_66696daa0d_0.get()
                                if value_90 is None:
                                    raise PortableFault(1, None)
                                value_91 = value_90.get()
                                value_89 = value_91
                            except PortableFault as value_92:
                                value_88 = value_92
                                value_89 = None
                            value_93 = local_t2p_l5769_66696daa0d_0.get()
                            if value_93 is None:
                                raise PortableFault(1, None)
                            value_94 = value_93.get()
                            value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                            value_96 = value_95 + 1.0
                            if value_88 is not None:
                                raise value_88
                            value_89._cell(1).value = value_96
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_97 = local_t2p_l5774_c90e7d247d_40
                            value_98 = value_97 == 38.0
                            if value_98:
                                try:
                                    value_99 = local_t2p_l5769_66696daa0d_0.get()
                                    if value_99 is None:
                                        raise PortableFault(1, None)
                                    value_100 = value_99.get()
                                    value_101 = (value_100._fields[1].get() if value_100._addressed & (1 << 1) else value_100._fields[1])
                                    local_t2p_l5775_70fe203e30_101 = value_101
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_103 = local_t2p_l5769_66696daa0d_0.get()
                                            if value_103 is None:
                                                raise PortableFault(1, None)
                                            value_104 = value_103.get()
                                            value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                                            value_106 = local_t2p_l5771_1d1e51aea6_5
                                            if value_106 is None:
                                                raise PortableFault(1, None)
                                            value_107 = value_106.get()
                                            value_108 = len(value_107.cells)
                                            value_109 = int(value_108) & ((1 << 64) - 1)
                                            value_110 = float(value_109)
                                            value_111 = value_105 < value_110
                                            value_112 = value_111
                                            if value_111:
                                                value_113 = local_t2p_l5771_1d1e51aea6_5
                                                if value_113 is None:
                                                    raise PortableFault(1, None)
                                                value_114 = value_113.get()
                                                value_115 = local_t2p_l5769_66696daa0d_0.get()
                                                if value_115 is None:
                                                    raise PortableFault(1, None)
                                                value_116 = value_115.get()
                                                value_117 = (value_116._fields[1].get() if value_116._addressed & (1 << 1) else value_116._fields[1])
                                                value_118 = value_117
                                                if math.isnan(value_118):
                                                    value_118 = 0
                                                elif math.isinf(value_118):
                                                    value_118 = ((1 << 64) - 1) if value_118 > 0 else 0
                                                else:
                                                    value_118 = int(value_118)
                                                value_119 = int(value_118) & ((1 << 64) - 1)
                                                if value_119 < 0 or value_119 >= len(value_114.cells):
                                                    raise PortableFault(1, None)
                                                value_120 = value_114.cells[value_119].get()
                                                value_121 = value_120 != 59.0
                                                value_112 = value_121
                                            value_122 = value_112
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_122:
                                            break
                                        try:
                                            def value_123():
                                                nonlocal local_t2p_l5772_3e1735670c_9, local_t2p_l5773_38ba8efb08_10, local_t2p_l5774_c90e7d247d_40, local_t2p_l5775_70fe203e30_101
                                                try:
                                                    value_124 = None
                                                    try:
                                                        value_126 = local_t2p_l5769_66696daa0d_0.get()
                                                        if value_126 is None:
                                                            raise PortableFault(1, None)
                                                        value_127 = value_126.get()
                                                        value_125 = value_127
                                                    except PortableFault as value_128:
                                                        value_124 = value_128
                                                        value_125 = None
                                                    value_129 = local_t2p_l5769_66696daa0d_0.get()
                                                    if value_129 is None:
                                                        raise PortableFault(1, None)
                                                    value_130 = value_129.get()
                                                    value_131 = (value_130._fields[1].get() if value_130._addressed & (1 << 1) else value_130._fields[1])
                                                    value_132 = value_131 + 1.0
                                                    if value_124 is not None:
                                                        raise value_124
                                                    value_125._cell(1).value = value_132
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_123()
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
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l5769_66696daa0d_0.get()
                                    _stmt_stack[-1].append(value_133)
                                    if value_133 is None:
                                        raise PortableFault(1, None)
                                    value_134 = value_133.get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = (value_134._fields[1].get() if value_134._addressed & (1 << 1) else value_134._fields[1])
                                    value_136 = local_t2p_l5771_1d1e51aea6_5
                                    if value_136 is None:
                                        raise PortableFault(1, None)
                                    value_137 = value_136.get()
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = len(value_137.cells)
                                    value_139 = int(value_138) & ((1 << 64) - 1)
                                    value_140 = float(value_139)
                                    value_141 = value_135 >= value_140
                                    if value_141:
                                        def value_142():
                                            nonlocal local_t2p_l5772_3e1735670c_9, local_t2p_l5773_38ba8efb08_10, local_t2p_l5774_c90e7d247d_40, local_t2p_l5775_70fe203e30_101
                                            _stmt_stack.append([])
                                            try:
                                                value_143 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_142()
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
                                    value_144 = local_t2p_l5771_1d1e51aea6_5
                                    if value_144 is None:
                                        raise PortableFault(1, None)
                                    value_145 = value_144.get()
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = local_t2p_l5775_70fe203e30_101
                                    value_147 = value_146
                                    if math.isnan(value_147):
                                        value_147 = 0
                                    elif math.isinf(value_147):
                                        value_147 = ((1 << 64) - 1) if value_147 > 0 else 0
                                    else:
                                        value_147 = int(value_147)
                                    value_148 = int(value_147) & ((1 << 64) - 1)
                                    value_149 = local_t2p_l5769_66696daa0d_0.get()
                                    _stmt_stack[-1].append(value_149)
                                    if value_149 is None:
                                        raise PortableFault(1, None)
                                    value_150 = value_149.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = (value_150._fields[1].get() if value_150._addressed & (1 << 1) else value_150._fields[1])
                                    value_152 = value_151
                                    if math.isnan(value_152):
                                        value_152 = 0
                                    elif math.isinf(value_152):
                                        value_152 = ((1 << 64) - 1) if value_152 > 0 else 0
                                    else:
                                        value_152 = int(value_152)
                                    value_153 = int(value_152) & ((1 << 64) - 1)
                                    if value_148 < 0 or value_153 < value_148 or value_153 > len(value_145.cells):
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    value_154 = _roots.keep(bytearray())
                                    for value_155 in range(value_148, value_153):
                                        value_156 = _roots.keep(value_145.cells[value_155].get())
                                        if not (0 <= value_156 <= 65535) or int(value_156) != value_156:
                                            raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                        value_157 = int(value_156)
                                        value_154.append(value_157 & 255)
                                        value_154.append(value_157 >> 8)
                                    try:
                                        value_158 = value_154.decode('utf-16-le')
                                    except UnicodeDecodeError:
                                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                    local_t2p_l5776_744e2ca287_158 = value_158
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_160 = None
                                    try:
                                        value_162 = local_t2p_l5769_66696daa0d_0.get()
                                        if value_162 is None:
                                            raise PortableFault(1, None)
                                        value_163 = value_162.get()
                                        value_161 = value_163
                                    except PortableFault as value_164:
                                        value_160 = value_164
                                        value_161 = None
                                    value_165 = local_t2p_l5769_66696daa0d_0.get()
                                    if value_165 is None:
                                        raise PortableFault(1, None)
                                    value_166 = value_165.get()
                                    value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
                                    value_168 = value_167 + 1.0
                                    if value_160 is not None:
                                        raise value_160
                                    value_161._cell(1).value = value_168
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_169 = local_t2p_l5776_744e2ca287_158
                                    value_170 = value_169 == "amp"
                                    if value_170:
                                        def value_171():
                                            nonlocal local_t2p_l5772_3e1735670c_9, local_t2p_l5773_38ba8efb08_10, local_t2p_l5774_c90e7d247d_40, local_t2p_l5775_70fe203e30_101, local_t2p_l5776_744e2ca287_158
                                            try:
                                                value_172 = local_t2p_l5773_38ba8efb08_10
                                                value_173 = value_172 + "&"
                                                local_t2p_l5773_38ba8efb08_10 = value_173
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_171()
                                    else:
                                        def value_174():
                                            nonlocal local_t2p_l5772_3e1735670c_9, local_t2p_l5773_38ba8efb08_10, local_t2p_l5774_c90e7d247d_40, local_t2p_l5775_70fe203e30_101, local_t2p_l5776_744e2ca287_158
                                            with _roots.heap.statement_context:
                                                value_175 = local_t2p_l5776_744e2ca287_158
                                                value_176 = value_175 == "lt"
                                                if value_176:
                                                    try:
                                                        value_177 = local_t2p_l5773_38ba8efb08_10
                                                        value_178 = value_177 + "<"
                                                        local_t2p_l5773_38ba8efb08_10 = value_178
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_179 = local_t2p_l5776_744e2ca287_158
                                                        value_180 = value_179 == "gt"
                                                        if value_180:
                                                            try:
                                                                value_181 = local_t2p_l5773_38ba8efb08_10
                                                                value_182 = value_181 + ">"
                                                                local_t2p_l5773_38ba8efb08_10 = value_182
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_183 = local_t2p_l5776_744e2ca287_158
                                                                value_184 = value_183 == "quot"
                                                                if value_184:
                                                                    try:
                                                                        value_185 = local_t2p_l5773_38ba8efb08_10
                                                                        value_186 = value_185 + "\""
                                                                        local_t2p_l5773_38ba8efb08_10 = value_186
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_187 = local_t2p_l5776_744e2ca287_158
                                                                        value_188 = value_187 == "apos"
                                                                        if value_188:
                                                                            try:
                                                                                value_189 = local_t2p_l5773_38ba8efb08_10
                                                                                value_190 = value_189 + "'"
                                                                                local_t2p_l5773_38ba8efb08_10 = value_190
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                value_191 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                        value_174()
                            else:
                                with _roots.heap.statement_context:
                                    value_192 = local_t2p_l5774_c90e7d247d_40
                                    value_193 = value_192 == 13.0
                                    value_194 = value_193
                                    if value_193:
                                        value_195 = local_t2p_l5769_66696daa0d_0.get()
                                        _stmt_stack[-1].append(value_195)
                                        if value_195 is None:
                                            raise PortableFault(1, None)
                                        value_196 = value_195.get()
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = (value_196._fields[1].get() if value_196._addressed & (1 << 1) else value_196._fields[1])
                                        value_198 = local_t2p_l5771_1d1e51aea6_5
                                        if value_198 is None:
                                            raise PortableFault(1, None)
                                        value_199 = value_198.get()
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = len(value_199.cells)
                                        value_201 = int(value_200) & ((1 << 64) - 1)
                                        value_202 = float(value_201)
                                        value_203 = value_197 < value_202
                                        value_194 = value_203
                                    value_204 = value_194
                                    if value_194:
                                        value_205 = local_t2p_l5771_1d1e51aea6_5
                                        if value_205 is None:
                                            raise PortableFault(1, None)
                                        value_206 = value_205.get()
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = local_t2p_l5769_66696daa0d_0.get()
                                        _stmt_stack[-1].append(value_207)
                                        if value_207 is None:
                                            raise PortableFault(1, None)
                                        value_208 = value_207.get()
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = (value_208._fields[1].get() if value_208._addressed & (1 << 1) else value_208._fields[1])
                                        value_210 = value_209
                                        if math.isnan(value_210):
                                            value_210 = 0
                                        elif math.isinf(value_210):
                                            value_210 = ((1 << 64) - 1) if value_210 > 0 else 0
                                        else:
                                            value_210 = int(value_210)
                                        value_211 = int(value_210) & ((1 << 64) - 1)
                                        if value_211 < 0 or value_211 >= len(value_206.cells):
                                            raise PortableFault(1, None)
                                        value_212 = value_206.cells[value_211].get()
                                        value_213 = value_212 == 10.0
                                        value_204 = value_213
                                    if value_204:
                                        def value_214():
                                            nonlocal local_t2p_l5772_3e1735670c_9, local_t2p_l5773_38ba8efb08_10, local_t2p_l5774_c90e7d247d_40
                                            try:
                                                value_215 = None
                                                try:
                                                    value_217 = local_t2p_l5769_66696daa0d_0.get()
                                                    if value_217 is None:
                                                        raise PortableFault(1, None)
                                                    value_218 = value_217.get()
                                                    value_216 = value_218
                                                except PortableFault as value_219:
                                                    value_215 = value_219
                                                    value_216 = None
                                                value_220 = local_t2p_l5769_66696daa0d_0.get()
                                                if value_220 is None:
                                                    raise PortableFault(1, None)
                                                value_221 = value_220.get()
                                                value_222 = (value_221._fields[1].get() if value_221._addressed & (1 << 1) else value_221._fields[1])
                                                value_223 = value_222 + 1.0
                                                if value_215 is not None:
                                                    raise value_215
                                                value_216._cell(1).value = value_223
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_214()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_224 = local_t2p_l5773_38ba8efb08_10
                                    value_225 = local_t2p_l5770_8634c7357c_1.get()
                                    value_226 = value_225 == 60.0
                                    if value_226:
                                        value_227 = "\n"
                                    else:
                                        value_227 = " "
                                    value_228 = value_224 + value_227
                                    local_t2p_l5773_38ba8efb08_10 = value_228
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_229 = local_t2p_l5769_66696daa0d_0.get()
                            if value_229 is None:
                                raise PortableFault(1, None)
                            value_230 = value_229.get()
                            value_231 = (value_230._fields[1].get() if value_230._addressed & (1 << 1) else value_230._fields[1])
                            local_t2p_l5772_3e1735670c_9 = value_231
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
            _stmt_stack.append([])
            try:
                value_232 = local_t2p_l5773_38ba8efb08_10
                value_233 = local_t2p_l5771_1d1e51aea6_5
                if value_233 is None:
                    raise PortableFault(1, None)
                value_234 = value_233.get()
                _stmt_stack[-1].append(value_234)
                value_235 = local_t2p_l5772_3e1735670c_9
                value_236 = value_235
                if math.isnan(value_236):
                    value_236 = 0
                elif math.isinf(value_236):
                    value_236 = ((1 << 64) - 1) if value_236 > 0 else 0
                else:
                    value_236 = int(value_236)
                value_237 = int(value_236) & ((1 << 64) - 1)
                value_238 = local_t2p_l5769_66696daa0d_0.get()
                _stmt_stack[-1].append(value_238)
                if value_238 is None:
                    raise PortableFault(1, None)
                value_239 = value_238.get()
                _stmt_stack[-1].append(value_239)
                value_240 = (value_239._fields[1].get() if value_239._addressed & (1 << 1) else value_239._fields[1])
                value_241 = value_240
                if math.isnan(value_241):
                    value_241 = 0
                elif math.isinf(value_241):
                    value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                else:
                    value_241 = int(value_241)
                value_242 = int(value_241) & ((1 << 64) - 1)
                if value_237 < 0 or value_242 < value_237 or value_242 > len(value_234.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_243 = _roots.keep(bytearray())
                for value_244 in range(value_237, value_242):
                    value_245 = _roots.keep(value_234.cells[value_244].get())
                    if not (0 <= value_245 <= 65535) or int(value_245) != value_245:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_246 = int(value_245)
                    value_243.append(value_246 & 255)
                    value_243.append(value_246 >> 8)
                try:
                    value_247 = value_243.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_248 = value_232 + value_247
                return value_248
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0 = False
def fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0(state, local_t2p_l5777_f9b4c0ab00_0, local_t2p_l5778_c2f5dea991_1) -> None:
    "Generated function: fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0"
    global _linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0, unit_aae94d9c4648, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0:
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_namespace_ts_jsParseInert_3e2032d3e0 = True
    with state._heap.frame(state, (local_t2p_l5777_f9b4c0ab00_0, local_t2p_l5778_c2f5dea991_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l5778_c2f5dea991_1.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l5779_a8eb3df5f1_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l5779_a8eb3df5f1_6)
                    value_9 = value_8
                local_t2p_l5780_339b2fce7b_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_11 = local_t2p_l5780_339b2fce7b_9.get()
                        value_12 = Type_t2p_rt_browser_namespace_ts_XmlInput_265_ff75973086(value_11, 0.0)
                        local_t2p_l5781_97d3b22cc4_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l5781_97d3b22cc4_12)
                    value_15 = value_14
                local_t2p_l5782_86cbfb1548_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l5777_f9b4c0ab00_0.get()
                _stmt_stack[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _stmt_stack[-1].append(value_18)
                value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                _stmt_stack[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = len(value_20.cells)
                value_22 = int(value_21) & ((1 << 64) - 1)
                value_23 = float(value_22)
                value_24 = value_23 != 1.0
                value_25 = value_24
                if not value_24:
                    value_26 = local_t2p_l5777_f9b4c0ab00_0.get()
                    _stmt_stack[-1].append(value_26)
                    if value_26 is None:
                        raise PortableFault(1, None)
                    value_27 = value_26.get()
                    _stmt_stack[-1].append(value_27)
                    value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = 0.0
                    if math.isnan(value_30):
                        value_30 = 0
                    elif math.isinf(value_30):
                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                    else:
                        value_30 = int(value_30)
                    value_31 = int(value_30) & ((1 << 64) - 1)
                    if value_31 < 0 or value_31 >= len(value_29.cells):
                        raise PortableFault(1, None)
                    value_32 = value_29.cells[value_31].get()
                    _stmt_stack[-1].append(value_32)
                    if value_32 is None:
                        raise PortableFault(1, None)
                    value_33 = value_32.get()
                    _stmt_stack[-1].append(value_33)
                    value_34 = (value_33._fields[6].get() if value_33._addressed & (1 << 6) else value_33._fields[6])
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = len(value_35.cells)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    value_38 = float(value_37)
                    value_39 = value_38 != 0.0
                    value_25 = value_39
                if value_25:
                    _stmt_stack.append([])
                    try:
                        value_40 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                    except (_Return, _Thrown) as _stmt_error:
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
                local_t2p_l5783_2a9f0d302c_40 = 0.0
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_42 = local_t2p_l5782_86cbfb1548_15.get()
                        if value_42 is None:
                            raise PortableFault(1, None)
                        value_43 = value_42.get()
                        value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                        value_45 = local_t2p_l5780_339b2fce7b_9.get()
                        if value_45 is None:
                            raise PortableFault(1, None)
                        value_46 = value_45.get()
                        value_47 = len(value_46.cells)
                        value_48 = int(value_47) & ((1 << 64) - 1)
                        value_49 = float(value_48)
                        value_50 = value_44 < value_49
                        value_51 = value_50
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_51:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l5783_2a9f0d302c_40
                                value_53 = value_52 == 0.0
                                if value_53:
                                    _stmt_stack.append([])
                                    try:
                                        value_54 = local_t2p_l5782_86cbfb1548_15.get()
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_55)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_57 = local_t2p_l5782_86cbfb1548_15.get()
                                _stmt_stack[-1].append(value_57)
                                if value_57 is None:
                                    raise PortableFault(1, None)
                                value_58 = value_57.get()
                                _stmt_stack[-1].append(value_58)
                                value_59 = (value_58._fields[1].get() if value_58._addressed & (1 << 1) else value_58._fields[1])
                                value_60 = local_t2p_l5780_339b2fce7b_9.get()
                                _stmt_stack[-1].append(value_60)
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _stmt_stack[-1].append(value_61)
                                value_62 = len(value_61.cells)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                value_64 = float(value_63)
                                value_65 = value_59 == value_64
                                if value_65:
                                    _stmt_stack.append([])
                                    try:
                                        raise _Break()
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_66 = local_t2p_l5780_339b2fce7b_9.get()
                                _stmt_stack[-1].append(value_66)
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l5782_86cbfb1548_15.get()
                                _stmt_stack[-1].append(value_68)
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68.get()
                                _stmt_stack[-1].append(value_69)
                                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                                value_71 = value_70
                                if math.isnan(value_71):
                                    value_71 = 0
                                elif math.isinf(value_71):
                                    value_71 = ((1 << 64) - 1) if value_71 > 0 else 0
                                else:
                                    value_71 = int(value_71)
                                value_72 = int(value_71) & ((1 << 64) - 1)
                                if value_72 < 0 or value_72 >= len(value_67.cells):
                                    raise PortableFault(1, None)
                                value_73 = value_67.cells[value_72].get()
                                value_74 = value_73 != 60.0
                                if value_74:
                                    _stmt_stack.append([])
                                    try:
                                        value_75 = local_t2p_l5783_2a9f0d302c_40
                                        value_76 = value_75 == 0.0
                                        if value_76:
                                            def value_77():
                                                nonlocal local_t2p_l5783_2a9f0d302c_40
                                                _stmt_stack.append([])
                                                try:
                                                    value_78 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_77()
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
                                        value_79 = local_t2p_l5777_f9b4c0ab00_0.get()
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l5782_86cbfb1548_15.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _Cell(60.0)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56(state, value_82, value_83)
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateText_1782__76331ba5d6(state, value_80, value_85)
                                        local_t2p_l5784_520a529128_86 = value_86
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_88 = None
                                        try:
                                            value_90 = local_t2p_l5777_f9b4c0ab00_0.get()
                                            if value_90 is None:
                                                raise PortableFault(1, None)
                                            value_91 = value_90.get()
                                            value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                            if value_92 is None:
                                                raise PortableFault(1, None)
                                            value_93 = value_92.get()
                                            value_94 = local_t2p_l5784_520a529128_86
                                            value_95 = value_94
                                            if math.isnan(value_95):
                                                value_95 = 0
                                            elif math.isinf(value_95):
                                                value_95 = ((1 << 64) - 1) if value_95 > 0 else 0
                                            else:
                                                value_95 = int(value_95)
                                            value_96 = int(value_95) & ((1 << 64) - 1)
                                            if value_96 < 0 or value_96 >= len(value_93.cells):
                                                raise PortableFault(1, None)
                                            value_97 = value_93.cells[value_96].get()
                                            if value_97 is None:
                                                raise PortableFault(1, None)
                                            value_98 = value_97.get()
                                            value_89 = value_98
                                        except PortableFault as value_99:
                                            value_88 = value_99
                                            value_89 = None
                                        value_100 = local_t2p_l5783_2a9f0d302c_40
                                        if value_88 is not None:
                                            raise value_88
                                        value_89._cell(5).value = value_100
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_101 = local_t2p_l5777_f9b4c0ab00_0.get()
                                        _stmt_stack[-1].append(value_101)
                                        if value_101 is None:
                                            raise PortableFault(1, None)
                                        value_102 = value_101.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = (value_102._fields[1].get() if value_102._addressed & (1 << 1) else value_102._fields[1])
                                        _stmt_stack[-1].append(value_103)
                                        if value_103 is None:
                                            raise PortableFault(1, None)
                                        value_104 = value_103.get()
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l5783_2a9f0d302c_40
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
                                        value_110 = (value_109._fields[6].get() if value_109._addressed & (1 << 6) else value_109._fields[6])
                                        _stmt_stack[-1].append(value_110)
                                        if value_110 is None:
                                            raise PortableFault(1, None)
                                        value_111 = value_110.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = local_t2p_l5784_520a529128_86
                                        value_113 = value_111.capacity
                                        try:
                                            value_111.cells.append(_Cell(value_112))
                                            value_114 = len(value_111.cells)
                                            value_111.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                                            if value_111.capacity != value_113:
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
                                value_115 = None
                                try:
                                    value_117 = local_t2p_l5782_86cbfb1548_15.get()
                                    if value_117 is None:
                                        raise PortableFault(1, None)
                                    value_118 = value_117.get()
                                    value_116 = value_118
                                except PortableFault as value_119:
                                    value_115 = value_119
                                    value_116 = None
                                value_120 = local_t2p_l5782_86cbfb1548_15.get()
                                if value_120 is None:
                                    raise PortableFault(1, None)
                                value_121 = value_120.get()
                                value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                                value_123 = value_122 + 1.0
                                if value_115 is not None:
                                    raise value_115
                                value_116._cell(1).value = value_123
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_124 = local_t2p_l5782_86cbfb1548_15.get()
                                _stmt_stack[-1].append(value_124)
                                if value_124 is None:
                                    raise PortableFault(1, None)
                                value_125 = value_124.get()
                                _stmt_stack[-1].append(value_125)
                                value_126 = (value_125._fields[1].get() if value_125._addressed & (1 << 1) else value_125._fields[1])
                                value_127 = local_t2p_l5780_339b2fce7b_9.get()
                                _stmt_stack[-1].append(value_127)
                                if value_127 is None:
                                    raise PortableFault(1, None)
                                value_128 = value_127.get()
                                _stmt_stack[-1].append(value_128)
                                value_129 = len(value_128.cells)
                                value_130 = int(value_129) & ((1 << 64) - 1)
                                value_131 = float(value_130)
                                value_132 = value_126 == value_131
                                if value_132:
                                    _stmt_stack.append([])
                                    try:
                                        value_133 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_134 = local_t2p_l5780_339b2fce7b_9.get()
                                _stmt_stack[-1].append(value_134)
                                if value_134 is None:
                                    raise PortableFault(1, None)
                                value_135 = value_134.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = local_t2p_l5782_86cbfb1548_15.get()
                                _stmt_stack[-1].append(value_136)
                                if value_136 is None:
                                    raise PortableFault(1, None)
                                value_137 = value_136.get()
                                _stmt_stack[-1].append(value_137)
                                value_138 = (value_137._fields[1].get() if value_137._addressed & (1 << 1) else value_137._fields[1])
                                value_139 = value_138
                                if math.isnan(value_139):
                                    value_139 = 0
                                elif math.isinf(value_139):
                                    value_139 = ((1 << 64) - 1) if value_139 > 0 else 0
                                else:
                                    value_139 = int(value_139)
                                value_140 = int(value_139) & ((1 << 64) - 1)
                                if value_140 < 0 or value_140 >= len(value_135.cells):
                                    raise PortableFault(1, None)
                                value_141 = value_135.cells[value_140].get()
                                value_142 = value_141 == 47.0
                                if value_142:
                                    try:
                                        value_143 = None
                                        try:
                                            value_145 = local_t2p_l5782_86cbfb1548_15.get()
                                            if value_145 is None:
                                                raise PortableFault(1, None)
                                            value_146 = value_145.get()
                                            value_144 = value_146
                                        except PortableFault as value_147:
                                            value_143 = value_147
                                            value_144 = None
                                        value_148 = local_t2p_l5782_86cbfb1548_15.get()
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148.get()
                                        value_150 = (value_149._fields[1].get() if value_149._addressed & (1 << 1) else value_149._fields[1])
                                        value_151 = value_150 + 1.0
                                        if value_143 is not None:
                                            raise value_143
                                        value_144._cell(1).value = value_151
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_152 = local_t2p_l5783_2a9f0d302c_40
                                        value_153 = value_152 == 0.0
                                        value_154 = value_153
                                        if not value_153:
                                            value_155 = local_t2p_l5782_86cbfb1548_15.get()
                                            _stmt_stack[-1].append(value_155)
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, value_156)
                                            value_158 = local_t2p_l5777_f9b4c0ab00_0.get()
                                            _stmt_stack[-1].append(value_158)
                                            if value_158 is None:
                                                raise PortableFault(1, None)
                                            value_159 = value_158.get()
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                                            _stmt_stack[-1].append(value_160)
                                            if value_160 is None:
                                                raise PortableFault(1, None)
                                            value_161 = value_160.get()
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = local_t2p_l5783_2a9f0d302c_40
                                            value_163 = value_162
                                            if math.isnan(value_163):
                                                value_163 = 0
                                            elif math.isinf(value_163):
                                                value_163 = ((1 << 64) - 1) if value_163 > 0 else 0
                                            else:
                                                value_163 = int(value_163)
                                            value_164 = int(value_163) & ((1 << 64) - 1)
                                            if value_164 < 0 or value_164 >= len(value_161.cells):
                                                raise PortableFault(1, None)
                                            value_165 = value_161.cells[value_164].get()
                                            _stmt_stack[-1].append(value_165)
                                            if value_165 is None:
                                                raise PortableFault(1, None)
                                            value_166 = value_165.get()
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = (value_166._fields[1].get() if value_166._addressed & (1 << 1) else value_166._fields[1])
                                            value_168 = value_157 != value_167
                                            value_154 = value_168
                                        if value_154:
                                            def value_169():
                                                nonlocal local_t2p_l5783_2a9f0d302c_40
                                                _stmt_stack.append([])
                                                try:
                                                    value_170 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_169()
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
                                        value_171 = local_t2p_l5782_86cbfb1548_15.get()
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_172)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_174 = local_t2p_l5782_86cbfb1548_15.get()
                                        _stmt_stack[-1].append(value_174)
                                        if value_174 is None:
                                            raise PortableFault(1, None)
                                        value_175 = value_174.get()
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = (value_175._fields[1].get() if value_175._addressed & (1 << 1) else value_175._fields[1])
                                        value_177 = local_t2p_l5780_339b2fce7b_9.get()
                                        _stmt_stack[-1].append(value_177)
                                        if value_177 is None:
                                            raise PortableFault(1, None)
                                        value_178 = value_177.get()
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = len(value_178.cells)
                                        value_180 = int(value_179) & ((1 << 64) - 1)
                                        value_181 = float(value_180)
                                        value_182 = value_176 >= value_181
                                        value_183 = value_182
                                        if not value_182:
                                            value_184 = local_t2p_l5780_339b2fce7b_9.get()
                                            _stmt_stack[-1].append(value_184)
                                            if value_184 is None:
                                                raise PortableFault(1, None)
                                            value_185 = value_184.get()
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = local_t2p_l5782_86cbfb1548_15.get()
                                            _stmt_stack[-1].append(value_186)
                                            if value_186 is None:
                                                raise PortableFault(1, None)
                                            value_187 = value_186.get()
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = (value_187._fields[1].get() if value_187._addressed & (1 << 1) else value_187._fields[1])
                                            value_189 = value_188
                                            if math.isnan(value_189):
                                                value_189 = 0
                                            elif math.isinf(value_189):
                                                value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                                            else:
                                                value_189 = int(value_189)
                                            value_190 = int(value_189) & ((1 << 64) - 1)
                                            if value_190 < 0 or value_190 >= len(value_185.cells):
                                                raise PortableFault(1, None)
                                            value_191 = value_185.cells[value_190].get()
                                            value_192 = value_191 != 62.0
                                            value_183 = value_192
                                        if value_183:
                                            def value_193():
                                                nonlocal local_t2p_l5783_2a9f0d302c_40
                                                _stmt_stack.append([])
                                                try:
                                                    value_194 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_193()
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
                                        value_195 = None
                                        try:
                                            value_197 = local_t2p_l5782_86cbfb1548_15.get()
                                            if value_197 is None:
                                                raise PortableFault(1, None)
                                            value_198 = value_197.get()
                                            value_196 = value_198
                                        except PortableFault as value_199:
                                            value_195 = value_199
                                            value_196 = None
                                        value_200 = local_t2p_l5782_86cbfb1548_15.get()
                                        if value_200 is None:
                                            raise PortableFault(1, None)
                                        value_201 = value_200.get()
                                        value_202 = (value_201._fields[1].get() if value_201._addressed & (1 << 1) else value_201._fields[1])
                                        value_203 = value_202 + 1.0
                                        if value_195 is not None:
                                            raise value_195
                                        value_196._cell(1).value = value_203
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_204 = local_t2p_l5777_f9b4c0ab00_0.get()
                                        if value_204 is None:
                                            raise PortableFault(1, None)
                                        value_205 = value_204.get()
                                        value_206 = (value_205._fields[1].get() if value_205._addressed & (1 << 1) else value_205._fields[1])
                                        if value_206 is None:
                                            raise PortableFault(1, None)
                                        value_207 = value_206.get()
                                        value_208 = local_t2p_l5783_2a9f0d302c_40
                                        value_209 = value_208
                                        if math.isnan(value_209):
                                            value_209 = 0
                                        elif math.isinf(value_209):
                                            value_209 = ((1 << 64) - 1) if value_209 > 0 else 0
                                        else:
                                            value_209 = int(value_209)
                                        value_210 = int(value_209) & ((1 << 64) - 1)
                                        if value_210 < 0 or value_210 >= len(value_207.cells):
                                            raise PortableFault(1, None)
                                        value_211 = value_207.cells[value_210].get()
                                        if value_211 is None:
                                            raise PortableFault(1, None)
                                        value_212 = value_211.get()
                                        value_213 = (value_212._fields[5].get() if value_212._addressed & (1 << 5) else value_212._fields[5])
                                        local_t2p_l5783_2a9f0d302c_40 = value_213
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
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
                                value_214 = local_t2p_l5783_2a9f0d302c_40
                                value_215 = value_214 == 0.0
                                value_216 = value_215
                                if value_215:
                                    value_217 = local_t2p_l5777_f9b4c0ab00_0.get()
                                    _stmt_stack[-1].append(value_217)
                                    if value_217 is None:
                                        raise PortableFault(1, None)
                                    value_218 = value_217.get()
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = (value_218._fields[1].get() if value_218._addressed & (1 << 1) else value_218._fields[1])
                                    _stmt_stack[-1].append(value_219)
                                    if value_219 is None:
                                        raise PortableFault(1, None)
                                    value_220 = value_219.get()
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = 0.0
                                    if math.isnan(value_221):
                                        value_221 = 0
                                    elif math.isinf(value_221):
                                        value_221 = ((1 << 64) - 1) if value_221 > 0 else 0
                                    else:
                                        value_221 = int(value_221)
                                    value_222 = int(value_221) & ((1 << 64) - 1)
                                    if value_222 < 0 or value_222 >= len(value_220.cells):
                                        raise PortableFault(1, None)
                                    value_223 = value_220.cells[value_222].get()
                                    _stmt_stack[-1].append(value_223)
                                    if value_223 is None:
                                        raise PortableFault(1, None)
                                    value_224 = value_223.get()
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = (value_224._fields[6].get() if value_224._addressed & (1 << 6) else value_224._fields[6])
                                    _stmt_stack[-1].append(value_225)
                                    if value_225 is None:
                                        raise PortableFault(1, None)
                                    value_226 = value_225.get()
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = len(value_226.cells)
                                    value_228 = int(value_227) & ((1 << 64) - 1)
                                    value_229 = float(value_228)
                                    value_230 = value_229 != 0.0
                                    value_216 = value_230
                                if value_216:
                                    _stmt_stack.append([])
                                    try:
                                        value_231 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_232 = local_t2p_l5782_86cbfb1548_15.get()
                                _stmt_stack[-1].append(value_232)
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, value_233)
                                local_t2p_l5785_aaefc605e5_234 = value_234
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_236 = local_t2p_l5783_2a9f0d302c_40
                                value_237 = value_236 == 0.0
                                value_238 = value_237
                                if value_237:
                                    value_239 = local_t2p_l5785_aaefc605e5_234
                                    value_240 = value_239 != "svg"
                                    value_238 = value_240
                                if value_238:
                                    _stmt_stack.append([])
                                    try:
                                        value_241 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_242 = local_t2p_l5777_f9b4c0ab00_0.get()
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = local_t2p_l5785_aaefc605e5_234
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = _Cell("http://www.w3.org/2000/svg")
                                _stmt_stack[-1].append(value_246)
                                value_247 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_11_b098c25eb6(state, value_243, value_245, value_246)
                                local_t2p_l5786_e24bf3fc0f_247 = value_247
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_249 = local_t2p_l5777_f9b4c0ab00_0.get()
                                if value_249 is None:
                                    raise PortableFault(1, None)
                                value_250 = value_249.get()
                                value_251 = (value_250._fields[1].get() if value_250._addressed & (1 << 1) else value_250._fields[1])
                                if value_251 is None:
                                    raise PortableFault(1, None)
                                value_252 = value_251.get()
                                value_253 = local_t2p_l5786_e24bf3fc0f_247
                                value_254 = value_253
                                if math.isnan(value_254):
                                    value_254 = 0
                                elif math.isinf(value_254):
                                    value_254 = ((1 << 64) - 1) if value_254 > 0 else 0
                                else:
                                    value_254 = int(value_254)
                                value_255 = int(value_254) & ((1 << 64) - 1)
                                if value_255 < 0 or value_255 >= len(value_252.cells):
                                    raise PortableFault(1, None)
                                value_256 = value_252.cells[value_255].get()
                                local_t2p_l5787_25b3bf8626_256 = _roots.bind(_Cell(value_256))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_258 = local_t2p_l5783_2a9f0d302c_40
                                value_259 = value_258 != 0.0
                                local_t2p_l5788_4718379eaf_259 = value_259
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                local_t2p_l5789_a4be67c35b_260 = False
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_262 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_262:
                                            break
                                        try:
                                            def value_263():
                                                nonlocal local_t2p_l5783_2a9f0d302c_40, local_t2p_l5785_aaefc605e5_234, local_t2p_l5786_e24bf3fc0f_247, local_t2p_l5788_4718379eaf_259, local_t2p_l5789_a4be67c35b_260
                                                try:
                                                    value_264 = local_t2p_l5782_86cbfb1548_15.get()
                                                    if value_264 is None:
                                                        raise PortableFault(1, None)
                                                    value_265 = value_264.get()
                                                    value_266 = (value_265._fields[1].get() if value_265._addressed & (1 << 1) else value_265._fields[1])
                                                    local_t2p_l5790_b050f8a443_266 = value_266
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_268 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = _Cell(value_268)
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_269)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_271 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_271)
                                                    if value_271 is None:
                                                        raise PortableFault(1, None)
                                                    value_272 = value_271.get()
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = (value_272._fields[1].get() if value_272._addressed & (1 << 1) else value_272._fields[1])
                                                    value_274 = local_t2p_l5780_339b2fce7b_9.get()
                                                    _stmt_stack[-1].append(value_274)
                                                    if value_274 is None:
                                                        raise PortableFault(1, None)
                                                    value_275 = value_274.get()
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = len(value_275.cells)
                                                    value_277 = int(value_276) & ((1 << 64) - 1)
                                                    value_278 = float(value_277)
                                                    value_279 = value_273 >= value_278
                                                    if value_279:
                                                        with _roots.heap.statement_context:
                                                            value_280 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_281 = local_t2p_l5780_339b2fce7b_9.get()
                                                    _stmt_stack[-1].append(value_281)
                                                    if value_281 is None:
                                                        raise PortableFault(1, None)
                                                    value_282 = value_281.get()
                                                    _stmt_stack[-1].append(value_282)
                                                    value_283 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_283)
                                                    if value_283 is None:
                                                        raise PortableFault(1, None)
                                                    value_284 = value_283.get()
                                                    _stmt_stack[-1].append(value_284)
                                                    value_285 = (value_284._fields[1].get() if value_284._addressed & (1 << 1) else value_284._fields[1])
                                                    value_286 = value_285
                                                    if math.isnan(value_286):
                                                        value_286 = 0
                                                    elif math.isinf(value_286):
                                                        value_286 = ((1 << 64) - 1) if value_286 > 0 else 0
                                                    else:
                                                        value_286 = int(value_286)
                                                    value_287 = int(value_286) & ((1 << 64) - 1)
                                                    if value_287 < 0 or value_287 >= len(value_282.cells):
                                                        raise PortableFault(1, None)
                                                    value_288 = value_282.cells[value_287].get()
                                                    value_289 = value_288 == 47.0
                                                    if value_289:
                                                        try:
                                                            local_t2p_l5789_a4be67c35b_260 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_290 = None
                                                            try:
                                                                value_292 = local_t2p_l5782_86cbfb1548_15.get()
                                                                if value_292 is None:
                                                                    raise PortableFault(1, None)
                                                                value_293 = value_292.get()
                                                                value_291 = value_293
                                                            except PortableFault as value_294:
                                                                value_290 = value_294
                                                                value_291 = None
                                                            value_295 = local_t2p_l5782_86cbfb1548_15.get()
                                                            if value_295 is None:
                                                                raise PortableFault(1, None)
                                                            value_296 = value_295.get()
                                                            value_297 = (value_296._fields[1].get() if value_296._addressed & (1 << 1) else value_296._fields[1])
                                                            value_298 = value_297 + 1.0
                                                            if value_290 is not None:
                                                                raise value_290
                                                            value_291._cell(1).value = value_298
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_299 = local_t2p_l5780_339b2fce7b_9.get()
                                                    _stmt_stack[-1].append(value_299)
                                                    if value_299 is None:
                                                        raise PortableFault(1, None)
                                                    value_300 = value_299.get()
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_301)
                                                    if value_301 is None:
                                                        raise PortableFault(1, None)
                                                    value_302 = value_301.get()
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = (value_302._fields[1].get() if value_302._addressed & (1 << 1) else value_302._fields[1])
                                                    value_304 = value_303
                                                    if math.isnan(value_304):
                                                        value_304 = 0
                                                    elif math.isinf(value_304):
                                                        value_304 = ((1 << 64) - 1) if value_304 > 0 else 0
                                                    else:
                                                        value_304 = int(value_304)
                                                    value_305 = int(value_304) & ((1 << 64) - 1)
                                                    if value_305 < 0 or value_305 >= len(value_300.cells):
                                                        raise PortableFault(1, None)
                                                    value_306 = value_300.cells[value_305].get()
                                                    value_307 = value_306 == 62.0
                                                    if value_307:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_308 = local_t2p_l5790_b050f8a443_266
                                                    value_309 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_309)
                                                    if value_309 is None:
                                                        raise PortableFault(1, None)
                                                    value_310 = value_309.get()
                                                    _stmt_stack[-1].append(value_310)
                                                    value_311 = (value_310._fields[1].get() if value_310._addressed & (1 << 1) else value_310._fields[1])
                                                    value_312 = value_308 == value_311
                                                    if value_312:
                                                        with _roots.heap.statement_context:
                                                            value_313 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    value_314 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_314)
                                                    value_315 = _Cell(value_314)
                                                    _stmt_stack[-1].append(value_315)
                                                    value_316 = fn_t2p_rt_browser_namespace_ts_xmlName_3016_ddf8e6ca20(state, value_315)
                                                    local_t2p_l5791_91e8038690_316 = value_316
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_318 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_318)
                                                    value_319 = _Cell(value_318)
                                                    _stmt_stack[-1].append(value_319)
                                                    value_320 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_319)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_321 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_321)
                                                    if value_321 is None:
                                                        raise PortableFault(1, None)
                                                    value_322 = value_321.get()
                                                    _stmt_stack[-1].append(value_322)
                                                    value_323 = (value_322._fields[1].get() if value_322._addressed & (1 << 1) else value_322._fields[1])
                                                    value_324 = local_t2p_l5780_339b2fce7b_9.get()
                                                    _stmt_stack[-1].append(value_324)
                                                    if value_324 is None:
                                                        raise PortableFault(1, None)
                                                    value_325 = value_324.get()
                                                    _stmt_stack[-1].append(value_325)
                                                    value_326 = len(value_325.cells)
                                                    value_327 = int(value_326) & ((1 << 64) - 1)
                                                    value_328 = float(value_327)
                                                    value_329 = value_323 >= value_328
                                                    value_330 = value_329
                                                    if not value_329:
                                                        value_331 = local_t2p_l5780_339b2fce7b_9.get()
                                                        _stmt_stack[-1].append(value_331)
                                                        if value_331 is None:
                                                            raise PortableFault(1, None)
                                                        value_332 = value_331.get()
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = local_t2p_l5782_86cbfb1548_15.get()
                                                        _stmt_stack[-1].append(value_333)
                                                        if value_333 is None:
                                                            raise PortableFault(1, None)
                                                        value_334 = value_333.get()
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = (value_334._fields[1].get() if value_334._addressed & (1 << 1) else value_334._fields[1])
                                                        value_336 = value_335
                                                        if math.isnan(value_336):
                                                            value_336 = 0
                                                        elif math.isinf(value_336):
                                                            value_336 = ((1 << 64) - 1) if value_336 > 0 else 0
                                                        else:
                                                            value_336 = int(value_336)
                                                        value_337 = int(value_336) & ((1 << 64) - 1)
                                                        if value_337 < 0 or value_337 >= len(value_332.cells):
                                                            raise PortableFault(1, None)
                                                        value_338 = value_332.cells[value_337].get()
                                                        value_339 = value_338 != 61.0
                                                        value_330 = value_339
                                                    if value_330:
                                                        with _roots.heap.statement_context:
                                                            value_340 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                    else:
                                                        pass
                                                try:
                                                    value_341 = None
                                                    try:
                                                        value_343 = local_t2p_l5782_86cbfb1548_15.get()
                                                        if value_343 is None:
                                                            raise PortableFault(1, None)
                                                        value_344 = value_343.get()
                                                        value_342 = value_344
                                                    except PortableFault as value_345:
                                                        value_341 = value_345
                                                        value_342 = None
                                                    value_346 = local_t2p_l5782_86cbfb1548_15.get()
                                                    if value_346 is None:
                                                        raise PortableFault(1, None)
                                                    value_347 = value_346.get()
                                                    value_348 = (value_347._fields[1].get() if value_347._addressed & (1 << 1) else value_347._fields[1])
                                                    value_349 = value_348 + 1.0
                                                    if value_341 is not None:
                                                        raise value_341
                                                    value_342._cell(1).value = value_349
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_350 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_350)
                                                    value_351 = _Cell(value_350)
                                                    _stmt_stack[-1].append(value_351)
                                                    value_352 = fn_t2p_rt_browser_namespace_ts_skipXmlSpace_bb89f1083b(state, value_351)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_353 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_353)
                                                    if value_353 is None:
                                                        raise PortableFault(1, None)
                                                    value_354 = value_353.get()
                                                    _stmt_stack[-1].append(value_354)
                                                    value_355 = (value_354._fields[1].get() if value_354._addressed & (1 << 1) else value_354._fields[1])
                                                    value_356 = local_t2p_l5780_339b2fce7b_9.get()
                                                    _stmt_stack[-1].append(value_356)
                                                    if value_356 is None:
                                                        raise PortableFault(1, None)
                                                    value_357 = value_356.get()
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = len(value_357.cells)
                                                    value_359 = int(value_358) & ((1 << 64) - 1)
                                                    value_360 = float(value_359)
                                                    value_361 = value_355 >= value_360
                                                    if value_361:
                                                        with _roots.heap.statement_context:
                                                            value_362 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                    else:
                                                        pass
                                                try:
                                                    value_363 = local_t2p_l5780_339b2fce7b_9.get()
                                                    if value_363 is None:
                                                        raise PortableFault(1, None)
                                                    value_364 = value_363.get()
                                                    value_365 = local_t2p_l5782_86cbfb1548_15.get()
                                                    if value_365 is None:
                                                        raise PortableFault(1, None)
                                                    value_366 = value_365.get()
                                                    value_367 = (value_366._fields[1].get() if value_366._addressed & (1 << 1) else value_366._fields[1])
                                                    value_368 = value_367
                                                    if math.isnan(value_368):
                                                        value_368 = 0
                                                    elif math.isinf(value_368):
                                                        value_368 = ((1 << 64) - 1) if value_368 > 0 else 0
                                                    else:
                                                        value_368 = int(value_368)
                                                    value_369 = int(value_368) & ((1 << 64) - 1)
                                                    if value_369 < 0 or value_369 >= len(value_364.cells):
                                                        raise PortableFault(1, None)
                                                    value_370 = value_364.cells[value_369].get()
                                                    local_t2p_l5792_e57c78ea02_370 = value_370
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_372 = local_t2p_l5792_e57c78ea02_370
                                                    value_373 = value_372 != 34.0
                                                    value_374 = value_373
                                                    if value_373:
                                                        value_375 = local_t2p_l5792_e57c78ea02_370
                                                        value_376 = value_375 != 39.0
                                                        value_374 = value_376
                                                    if value_374:
                                                        with _roots.heap.statement_context:
                                                            value_377 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                    else:
                                                        pass
                                                try:
                                                    value_378 = None
                                                    try:
                                                        value_380 = local_t2p_l5782_86cbfb1548_15.get()
                                                        if value_380 is None:
                                                            raise PortableFault(1, None)
                                                        value_381 = value_380.get()
                                                        value_379 = value_381
                                                    except PortableFault as value_382:
                                                        value_378 = value_382
                                                        value_379 = None
                                                    value_383 = local_t2p_l5782_86cbfb1548_15.get()
                                                    if value_383 is None:
                                                        raise PortableFault(1, None)
                                                    value_384 = value_383.get()
                                                    value_385 = (value_384._fields[1].get() if value_384._addressed & (1 << 1) else value_384._fields[1])
                                                    value_386 = value_385 + 1.0
                                                    if value_378 is not None:
                                                        raise value_378
                                                    value_379._cell(1).value = value_386
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_387 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_387)
                                                    value_388 = _Cell(value_387)
                                                    _stmt_stack[-1].append(value_388)
                                                    value_389 = local_t2p_l5792_e57c78ea02_370
                                                    value_390 = _Cell(value_389)
                                                    _stmt_stack[-1].append(value_390)
                                                    value_391 = fn_t2p_rt_browser_namespace_ts_xmlText_3371_0622e82d56(state, value_388, value_390)
                                                    local_t2p_l5793_775e1b11de_391 = value_391
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_393 = local_t2p_l5782_86cbfb1548_15.get()
                                                    _stmt_stack[-1].append(value_393)
                                                    if value_393 is None:
                                                        raise PortableFault(1, None)
                                                    value_394 = value_393.get()
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = (value_394._fields[1].get() if value_394._addressed & (1 << 1) else value_394._fields[1])
                                                    value_396 = local_t2p_l5780_339b2fce7b_9.get()
                                                    _stmt_stack[-1].append(value_396)
                                                    if value_396 is None:
                                                        raise PortableFault(1, None)
                                                    value_397 = value_396.get()
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = len(value_397.cells)
                                                    value_399 = int(value_398) & ((1 << 64) - 1)
                                                    value_400 = float(value_399)
                                                    value_401 = value_395 >= value_400
                                                    if value_401:
                                                        with _roots.heap.statement_context:
                                                            value_402 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                    else:
                                                        pass
                                                try:
                                                    value_403 = None
                                                    try:
                                                        value_405 = local_t2p_l5782_86cbfb1548_15.get()
                                                        if value_405 is None:
                                                            raise PortableFault(1, None)
                                                        value_406 = value_405.get()
                                                        value_404 = value_406
                                                    except PortableFault as value_407:
                                                        value_403 = value_407
                                                        value_404 = None
                                                    value_408 = local_t2p_l5782_86cbfb1548_15.get()
                                                    if value_408 is None:
                                                        raise PortableFault(1, None)
                                                    value_409 = value_408.get()
                                                    value_410 = (value_409._fields[1].get() if value_409._addressed & (1 << 1) else value_409._fields[1])
                                                    value_411 = value_410 + 1.0
                                                    if value_403 is not None:
                                                        raise value_403
                                                    value_404._cell(1).value = value_411
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_412 = local_t2p_l5791_91e8038690_316
                                                    value_413 = value_412 == "xmlns"
                                                    if value_413:
                                                        with _roots.heap.statement_context:
                                                            value_414 = local_t2p_l5793_775e1b11de_391
                                                            value_415 = local_t2p_l5787_25b3bf8626_256.get()
                                                            _stmt_stack[-1].append(value_415)
                                                            if value_415 is None:
                                                                raise PortableFault(1, None)
                                                            value_416 = value_415.get()
                                                            _stmt_stack[-1].append(value_416)
                                                            value_417 = (value_416._fields[3].get() if value_416._addressed & (1 << 3) else value_416._fields[3])
                                                            value_418 = value_414 != value_417
                                                            if value_418:
                                                                with _roots.heap.statement_context:
                                                                    value_419 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                            else:
                                                                pass
                                                        try:
                                                            local_t2p_l5788_4718379eaf_259 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    try:
                                                        local_t2p_l5794_405f697ccb_419 = 0.0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_421 = local_t2p_l5794_405f697ccb_419
                                                                value_422 = local_t2p_l5787_25b3bf8626_256.get()
                                                                if value_422 is None:
                                                                    raise PortableFault(1, None)
                                                                value_423 = value_422.get()
                                                                value_424 = (value_423._fields[8].get() if value_423._addressed & (1 << 8) else value_423._fields[8])
                                                                if value_424 is None:
                                                                    raise PortableFault(1, None)
                                                                value_425 = value_424.get()
                                                                value_426 = len(value_425.cells)
                                                                value_427 = int(value_426) & ((1 << 64) - 1)
                                                                value_428 = float(value_427)
                                                                value_429 = value_421 < value_428
                                                                value_430 = value_429
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_430:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_431 = local_t2p_l5787_25b3bf8626_256.get()
                                                                    _stmt_stack[-1].append(value_431)
                                                                    if value_431 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_432 = value_431.get()
                                                                    _stmt_stack[-1].append(value_432)
                                                                    value_433 = (value_432._fields[8].get() if value_432._addressed & (1 << 8) else value_432._fields[8])
                                                                    _stmt_stack[-1].append(value_433)
                                                                    if value_433 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_434 = value_433.get()
                                                                    _stmt_stack[-1].append(value_434)
                                                                    value_435 = local_t2p_l5794_405f697ccb_419
                                                                    value_436 = value_435
                                                                    if math.isnan(value_436):
                                                                        value_436 = 0
                                                                    elif math.isinf(value_436):
                                                                        value_436 = ((1 << 64) - 1) if value_436 > 0 else 0
                                                                    else:
                                                                        value_436 = int(value_436)
                                                                    value_437 = int(value_436) & ((1 << 64) - 1)
                                                                    if value_437 < 0 or value_437 >= len(value_434.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_438 = value_434.cells[value_437].get()
                                                                    _stmt_stack[-1].append(value_438)
                                                                    if value_438 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_439 = value_438.get()
                                                                    _stmt_stack[-1].append(value_439)
                                                                    value_440 = (value_439._fields[0].get() if value_439._addressed & (1 << 0) else value_439._fields[0])
                                                                    value_441 = local_t2p_l5791_91e8038690_316
                                                                    value_442 = value_440 == value_441
                                                                    if value_442:
                                                                        with _roots.heap.statement_context:
                                                                            value_443 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                                                    else:
                                                                        pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                try:
                                                                    value_444 = local_t2p_l5794_405f697ccb_419
                                                                    value_445 = value_444 + 1.0
                                                                    local_t2p_l5794_405f697ccb_419 = value_445
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                with _roots.heap.statement_context:
                                                    value_446 = local_t2p_l5787_25b3bf8626_256.get()
                                                    _stmt_stack[-1].append(value_446)
                                                    if value_446 is None:
                                                        raise PortableFault(1, None)
                                                    value_447 = value_446.get()
                                                    _stmt_stack[-1].append(value_447)
                                                    value_448 = (value_447._fields[8].get() if value_447._addressed & (1 << 8) else value_447._fields[8])
                                                    _stmt_stack[-1].append(value_448)
                                                    if value_448 is None:
                                                        raise PortableFault(1, None)
                                                    value_449 = value_448.get()
                                                    _stmt_stack[-1].append(value_449)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_450 = local_t2p_l5791_91e8038690_316
                                                            value_451 = local_t2p_l5793_775e1b11de_391
                                                            value_452 = local_t2p_l5791_91e8038690_316
                                                            value_453 = value_452 == "xmlns"
                                                            if value_453:
                                                                value_454 = "http://www.w3.org/2000/xmlns/"
                                                            else:
                                                                value_454 = ""
                                                            value_455 = _roots.keep(unit_bc6bfd611a40.Type_t2p_rt_dom_document_ts_JsDomAttribute_33_69cce6807d(value_450, value_451, value_454, "", 0.0))
                                                            local_t2p_l5795_479a5730b1_455 = _roots.bind(_Cell(value_455))
                                                        value_457 = _roots.keep(local_t2p_l5795_479a5730b1_455)
                                                        value_458 = value_457
                                                    value_459 = value_449.capacity
                                                    try:
                                                        value_449.cells.append(_Cell(value_458))
                                                        value_460 = len(value_449.cells)
                                                        value_449.capacity = value_459 if value_460 <= value_459 else max(value_460, max(1, value_459 * 2))
                                                        if value_449.capacity != value_459:
                                                            value_449.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                            value_263()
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
                            _stmt_stack.append([])
                            try:
                                value_461 = local_t2p_l5788_4718379eaf_259
                                value_462 = not (value_461)
                                value_463 = value_462
                                if not value_462:
                                    value_464 = local_t2p_l5782_86cbfb1548_15.get()
                                    _stmt_stack[-1].append(value_464)
                                    if value_464 is None:
                                        raise PortableFault(1, None)
                                    value_465 = value_464.get()
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = (value_465._fields[1].get() if value_465._addressed & (1 << 1) else value_465._fields[1])
                                    value_467 = local_t2p_l5780_339b2fce7b_9.get()
                                    _stmt_stack[-1].append(value_467)
                                    if value_467 is None:
                                        raise PortableFault(1, None)
                                    value_468 = value_467.get()
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = len(value_468.cells)
                                    value_470 = int(value_469) & ((1 << 64) - 1)
                                    value_471 = float(value_470)
                                    value_472 = value_466 >= value_471
                                    value_463 = value_472
                                value_473 = value_463
                                if not value_463:
                                    value_474 = local_t2p_l5780_339b2fce7b_9.get()
                                    _stmt_stack[-1].append(value_474)
                                    if value_474 is None:
                                        raise PortableFault(1, None)
                                    value_475 = value_474.get()
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = local_t2p_l5782_86cbfb1548_15.get()
                                    _stmt_stack[-1].append(value_476)
                                    if value_476 is None:
                                        raise PortableFault(1, None)
                                    value_477 = value_476.get()
                                    _stmt_stack[-1].append(value_477)
                                    value_478 = (value_477._fields[1].get() if value_477._addressed & (1 << 1) else value_477._fields[1])
                                    value_479 = value_478
                                    if math.isnan(value_479):
                                        value_479 = 0
                                    elif math.isinf(value_479):
                                        value_479 = ((1 << 64) - 1) if value_479 > 0 else 0
                                    else:
                                        value_479 = int(value_479)
                                    value_480 = int(value_479) & ((1 << 64) - 1)
                                    if value_480 < 0 or value_480 >= len(value_475.cells):
                                        raise PortableFault(1, None)
                                    value_481 = value_475.cells[value_480].get()
                                    value_482 = value_481 != 62.0
                                    value_473 = value_482
                                if value_473:
                                    _stmt_stack.append([])
                                    try:
                                        value_483 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_484 = None
                                try:
                                    value_486 = local_t2p_l5782_86cbfb1548_15.get()
                                    if value_486 is None:
                                        raise PortableFault(1, None)
                                    value_487 = value_486.get()
                                    value_485 = value_487
                                except PortableFault as value_488:
                                    value_484 = value_488
                                    value_485 = None
                                value_489 = local_t2p_l5782_86cbfb1548_15.get()
                                if value_489 is None:
                                    raise PortableFault(1, None)
                                value_490 = value_489.get()
                                value_491 = (value_490._fields[1].get() if value_490._addressed & (1 << 1) else value_490._fields[1])
                                value_492 = value_491 + 1.0
                                if value_484 is not None:
                                    raise value_484
                                value_485._cell(1).value = value_492
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_493 = local_t2p_l5777_f9b4c0ab00_0.get()
                                _stmt_stack[-1].append(value_493)
                                if value_493 is None:
                                    raise PortableFault(1, None)
                                value_494 = value_493.get()
                                _stmt_stack[-1].append(value_494)
                                value_495 = (value_494._fields[1].get() if value_494._addressed & (1 << 1) else value_494._fields[1])
                                _stmt_stack[-1].append(value_495)
                                if value_495 is None:
                                    raise PortableFault(1, None)
                                value_496 = value_495.get()
                                _stmt_stack[-1].append(value_496)
                                value_497 = local_t2p_l5783_2a9f0d302c_40
                                value_498 = value_497
                                if math.isnan(value_498):
                                    value_498 = 0
                                elif math.isinf(value_498):
                                    value_498 = ((1 << 64) - 1) if value_498 > 0 else 0
                                else:
                                    value_498 = int(value_498)
                                value_499 = int(value_498) & ((1 << 64) - 1)
                                if value_499 < 0 or value_499 >= len(value_496.cells):
                                    raise PortableFault(1, None)
                                value_500 = value_496.cells[value_499].get()
                                _stmt_stack[-1].append(value_500)
                                if value_500 is None:
                                    raise PortableFault(1, None)
                                value_501 = value_500.get()
                                _stmt_stack[-1].append(value_501)
                                value_502 = (value_501._fields[6].get() if value_501._addressed & (1 << 6) else value_501._fields[6])
                                _stmt_stack[-1].append(value_502)
                                if value_502 is None:
                                    raise PortableFault(1, None)
                                value_503 = value_502.get()
                                _stmt_stack[-1].append(value_503)
                                value_504 = local_t2p_l5786_e24bf3fc0f_247
                                value_505 = value_503.capacity
                                try:
                                    value_503.cells.append(_Cell(value_504))
                                    value_506 = len(value_503.cells)
                                    value_503.capacity = value_505 if value_506 <= value_505 else max(value_506, max(1, value_505 * 2))
                                    if value_503.capacity != value_505:
                                        value_503.owner = object()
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
                                value_507 = None
                                try:
                                    value_509 = local_t2p_l5787_25b3bf8626_256.get()
                                    if value_509 is None:
                                        raise PortableFault(1, None)
                                    value_510 = value_509.get()
                                    value_508 = value_510
                                except PortableFault as value_511:
                                    value_507 = value_511
                                    value_508 = None
                                value_512 = local_t2p_l5783_2a9f0d302c_40
                                if value_507 is not None:
                                    raise value_507
                                value_508._cell(5).value = value_512
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_513 = local_t2p_l5789_a4be67c35b_260
                                value_514 = not (value_513)
                                if value_514:
                                    try:
                                        value_515 = local_t2p_l5786_e24bf3fc0f_247
                                        local_t2p_l5783_2a9f0d302c_40 = value_515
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
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            _stmt_stack.append([])
            try:
                value_516 = local_t2p_l5783_2a9f0d302c_40
                value_517 = value_516 != 0.0
                value_518 = value_517
                if not value_517:
                    value_519 = local_t2p_l5777_f9b4c0ab00_0.get()
                    _stmt_stack[-1].append(value_519)
                    if value_519 is None:
                        raise PortableFault(1, None)
                    value_520 = value_519.get()
                    _stmt_stack[-1].append(value_520)
                    value_521 = (value_520._fields[1].get() if value_520._addressed & (1 << 1) else value_520._fields[1])
                    _stmt_stack[-1].append(value_521)
                    if value_521 is None:
                        raise PortableFault(1, None)
                    value_522 = value_521.get()
                    _stmt_stack[-1].append(value_522)
                    value_523 = 0.0
                    if math.isnan(value_523):
                        value_523 = 0
                    elif math.isinf(value_523):
                        value_523 = ((1 << 64) - 1) if value_523 > 0 else 0
                    else:
                        value_523 = int(value_523)
                    value_524 = int(value_523) & ((1 << 64) - 1)
                    if value_524 < 0 or value_524 >= len(value_522.cells):
                        raise PortableFault(1, None)
                    value_525 = value_522.cells[value_524].get()
                    _stmt_stack[-1].append(value_525)
                    if value_525 is None:
                        raise PortableFault(1, None)
                    value_526 = value_525.get()
                    _stmt_stack[-1].append(value_526)
                    value_527 = (value_526._fields[6].get() if value_526._addressed & (1 << 6) else value_526._fields[6])
                    _stmt_stack[-1].append(value_527)
                    if value_527 is None:
                        raise PortableFault(1, None)
                    value_528 = value_527.get()
                    _stmt_stack[-1].append(value_528)
                    value_529 = len(value_528.cells)
                    value_530 = int(value_529) & ((1 << 64) - 1)
                    value_531 = float(value_530)
                    value_532 = value_531 != 1.0
                    value_518 = value_532
                if value_518:
                    _stmt_stack.append([])
                    try:
                        value_533 = fn_t2p_rt_browser_namespace_ts_invalidXml_2_12a89b358a(state)
                    except (_Return, _Thrown) as _stmt_error:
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
