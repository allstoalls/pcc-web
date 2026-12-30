# Generated Python functions and control flow; no executable IR payload.
from pcc_web.runtime import _css_access
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363337333733356636343631373436313566373437335f7334333733373334653666363436353566333233323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(1)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(2)

    @property
    def _slot_parent_e47125968b(self):
        return self._cell(3)

    @property
    def _slot_children_10910087de(self):
        return self._cell(4)

class Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363337333733356636343631373436313566373437335f7334333733373334343631373436313566333333313337"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_nodes_45978ecb29(self):
        return self._cell(0)

class Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363337333733356636343631373436313566373437335f7334333733373334333631373436313663366636373566333333363330"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_sheets_01c01800d6(self):
        return self._cell(0)

    @property
    def _slot_roots_a4e3c20a32(self):
        return self._cell(1)

_linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49 = False
def fn_t2p_rt_css_data_ts_cssData_421____71a1657a49(state, local_t2p_l6668_f53e30ccb1_0, local_t2p_l6669_7981fadbce_1, local_t2p_l6670_49d74933b4_2, local_t2p_l6671_09e4787780_3):
    "Generated function: fn_t2p_rt_css_data_ts_cssData_421____71a1657a49"
    global _linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssData_421____71a1657a49 = True
    with state._heap.frame(state, (local_t2p_l6668_f53e30ccb1_0, local_t2p_l6669_7981fadbce_1, local_t2p_l6670_49d74933b4_2, local_t2p_l6671_09e4787780_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6668_f53e30ccb1_0.get()
                _stmt_stack[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _stmt_stack[-1].append(value_6)
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                value_10 = local_t2p_l6669_7981fadbce_1.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = len(value_11.cells)
                value_13 = int(value_12) & ((1 << 64) - 1)
                value_14 = float(value_13)
                value_15 = value_9 != value_14
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l6668_f53e30ccb1_0.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _stmt_stack[-1].append(value_18)
                    value_19 = len(value_18.cells)
                    value_20 = int(value_19) & ((1 << 64) - 1)
                    value_21 = float(value_20)
                    value_22 = local_t2p_l6670_49d74933b4_2.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = len(value_23.cells)
                    value_25 = int(value_24) & ((1 << 64) - 1)
                    value_26 = float(value_25)
                    value_27 = value_21 != value_26
                    value_16 = value_27
                value_28 = value_16
                if not value_16:
                    value_29 = local_t2p_l6668_f53e30ccb1_0.get()
                    _stmt_stack[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = len(value_30.cells)
                    value_32 = int(value_31) & ((1 << 64) - 1)
                    value_33 = float(value_32)
                    value_34 = local_t2p_l6671_09e4787780_3.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = len(value_35.cells)
                    value_37 = int(value_36) & ((1 << 64) - 1)
                    value_38 = float(value_37)
                    value_39 = value_33 != value_38
                    value_28 = value_39
                value_40 = value_28
                if not value_28:
                    value_41 = local_t2p_l6668_f53e30ccb1_0.get()
                    _stmt_stack[-1].append(value_41)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _stmt_stack[-1].append(value_42)
                    value_43 = len(value_42.cells)
                    value_44 = int(value_43) & ((1 << 64) - 1)
                    value_45 = float(value_44)
                    value_46 = value_45 == 0.0
                    value_40 = value_46
                if value_40:
                    _stmt_stack.append([])
                    try:
                        value_47 = _Cell("t2p: CSS data columns differ")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_47)
                        _stmt_stack[-1].append(value_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_49 = _Vector([], 0)
                        local_t2p_l6672_c899f9cbdb_49 = _roots.bind(_Cell(value_49))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = _roots.keep(local_t2p_l6672_c899f9cbdb_49)
                    value_52 = value_51
                local_t2p_l6673_992172eb0d_52 = value_52
                _roots.scopes[-1].append(local_t2p_l6673_992172eb0d_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                    local_t2p_l6674_928052455f_53 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_55 = local_t2p_l6674_928052455f_53
                            value_56 = local_t2p_l6668_f53e30ccb1_0.get()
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
                            try:
                                value_63 = local_t2p_l6671_09e4787780_3.get()
                                if value_63 is None:
                                    raise PortableFault(1, None)
                                value_64 = value_63.get()
                                value_65 = local_t2p_l6674_928052455f_53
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
                                local_t2p_l6675_8c14fe4d6a_68 = value_68
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_70 = local_t2p_l6675_8c14fe4d6a_68
                                if 1.0 == 0.0:
                                    value_71 = float('nan')
                                else:
                                    try:
                                        value_71 = math.fmod(value_70, 1.0)
                                    except ValueError:
                                        value_71 = float('nan')
                                value_72 = value_71 != 0.0
                                value_73 = value_72
                                if not value_72:
                                    value_74 = local_t2p_l6675_8c14fe4d6a_68
                                    value_75 = -(1.0)
                                    value_76 = value_74 < value_75
                                    value_73 = value_76
                                value_77 = value_73
                                if not value_73:
                                    value_78 = local_t2p_l6675_8c14fe4d6a_68
                                    value_79 = local_t2p_l6674_928052455f_53
                                    value_80 = value_78 >= value_79
                                    value_77 = value_80
                                value_81 = value_77
                                if not value_77:
                                    value_82 = local_t2p_l6674_928052455f_53
                                    value_83 = value_82 == 0.0
                                    value_84 = local_t2p_l6675_8c14fe4d6a_68
                                    value_85 = -(1.0)
                                    value_86 = value_84 == value_85
                                    value_87 = value_83 != value_86
                                    value_81 = value_87
                                if value_81:
                                    with _roots.heap.statement_context:
                                        value_88 = _Cell("t2p: CSS data parent is outside its original tree")
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_88)
                                        _stmt_stack[-1].append(value_89)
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
                                value_90 = local_t2p_l6673_992172eb0d_52
                                if value_90 is None:
                                    raise PortableFault(1, None)
                                value_91 = value_90.get()
                                _stmt_stack[-1].append(value_91)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_92 = local_t2p_l6668_f53e30ccb1_0.get()
                                        _stmt_stack[-1].append(value_92)
                                        if value_92 is None:
                                            raise PortableFault(1, None)
                                        value_93 = value_92.get()
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = local_t2p_l6674_928052455f_53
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
                                        value_98 = local_t2p_l6669_7981fadbce_1.get()
                                        _stmt_stack[-1].append(value_98)
                                        if value_98 is None:
                                            raise PortableFault(1, None)
                                        value_99 = value_98.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = local_t2p_l6674_928052455f_53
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
                                        value_104 = local_t2p_l6670_49d74933b4_2.get()
                                        _stmt_stack[-1].append(value_104)
                                        if value_104 is None:
                                            raise PortableFault(1, None)
                                        value_105 = value_104.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = local_t2p_l6674_928052455f_53
                                        value_107 = value_106
                                        if math.isnan(value_107):
                                            value_107 = 0
                                        elif math.isinf(value_107):
                                            value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                        else:
                                            value_107 = int(value_107)
                                        value_108 = int(value_107) & ((1 << 64) - 1)
                                        if value_108 < 0 or value_108 >= len(value_105.cells):
                                            raise PortableFault(1, None)
                                        value_109 = value_105.cells[value_108].get()
                                        value_110 = local_t2p_l6675_8c14fe4d6a_68
                                        def value_111():
                                            nonlocal local_t2p_l6674_928052455f_53, local_t2p_l6675_8c14fe4d6a_68
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_112 = _Vector([], 0)
                                                    local_t2p_l6676_cfdf0cb69b_112 = _roots.bind(_Cell(value_112))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_114 = _roots.keep(local_t2p_l6676_cfdf0cb69b_112)
                                                value_115 = value_114
                                            return value_115
                                        value_116 = _roots.keep(value_111())
                                        value_117 = _roots.keep(Type_t2p_rt_css_data_ts_CssNode_222____d02483c93a(value_97, value_103, value_109, value_110, value_116))
                                        local_t2p_l6677_9cc688e88f_117 = _roots.bind(_Cell(value_117))
                                    value_119 = _roots.keep(local_t2p_l6677_9cc688e88f_117)
                                    value_120 = value_119
                                value_121 = value_91.capacity
                                try:
                                    value_91.cells.append(_Cell(value_120))
                                    value_122 = len(value_91.cells)
                                    value_91.capacity = value_121 if value_122 <= value_121 else max(value_122, max(1, value_121 * 2))
                                    if value_91.capacity != value_121:
                                        value_91.owner = object()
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
                                value_123 = local_t2p_l6675_8c14fe4d6a_68
                                value_124 = value_123 >= 0.0
                                if value_124:
                                    with _roots.heap.statement_context:
                                        value_125 = local_t2p_l6673_992172eb0d_52
                                        if value_125 is None:
                                            raise PortableFault(1, None)
                                        value_126 = value_125.get()
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = local_t2p_l6675_8c14fe4d6a_68
                                        value_128 = value_127
                                        if math.isnan(value_128):
                                            value_128 = 0
                                        elif math.isinf(value_128):
                                            value_128 = ((1 << 64) - 1) if value_128 > 0 else 0
                                        else:
                                            value_128 = int(value_128)
                                        value_129 = int(value_128) & ((1 << 64) - 1)
                                        if value_129 < 0 or value_129 >= len(value_126.cells):
                                            raise PortableFault(1, None)
                                        value_130 = value_126.cells[value_129].get()
                                        _stmt_stack[-1].append(value_130)
                                        if value_130 is None:
                                            raise PortableFault(1, None)
                                        value_131 = value_130.get()
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = (value_131._fields[4].get() if value_131._addressed & (1 << 4) else value_131._fields[4])
                                        _stmt_stack[-1].append(value_132)
                                        if value_132 is None:
                                            raise PortableFault(1, None)
                                        value_133 = value_132.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = local_t2p_l6674_928052455f_53
                                        value_135 = value_133.capacity
                                        try:
                                            value_133.cells.append(_Cell(value_134))
                                            value_136 = len(value_133.cells)
                                            value_133.capacity = value_135 if value_136 <= value_135 else max(value_136, max(1, value_135 * 2))
                                            if value_133.capacity != value_135:
                                                value_133.owner = object()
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
                                value_137 = local_t2p_l6674_928052455f_53
                                value_138 = value_137 + 1.0
                                local_t2p_l6674_928052455f_53 = value_138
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
                        value_139 = local_t2p_l6673_992172eb0d_52
                        value_140 = Type_t2p_rt_css_data_ts_CssData_317____200f4f825d(value_139)
                        local_t2p_l6678_08548a8ba5_140 = _roots.bind(_Cell(value_140))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = _roots.keep(local_t2p_l6678_08548a8ba5_140)
                    value_143 = value_142
                _roots.operands[0].append(value_143)
                return value_143
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

def fn_t2p_rt_css_data_ts_cssCatalog_1025____b272e0f104(state, local_t2p_l6679_2aad9bf2a2_0, local_t2p_l6680_2439fa06cc_1):
    "Generated function: fn_t2p_rt_css_data_ts_cssCatalog_1025____b272e0f104"
    with state._heap.frame(state, (local_t2p_l6679_2aad9bf2a2_0, local_t2p_l6680_2439fa06cc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l6679_2aad9bf2a2_0.get()
                        value_4 = local_t2p_l6680_2439fa06cc_1.get()
                        value_5 = Type_t2p_rt_css_data_ts_CssCatalog_360____efa6143935(value_3, value_4)
                        local_t2p_l6681_06bae5d152_5 = _roots.bind(_Cell(value_5))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = _roots.keep(local_t2p_l6681_06bae5d152_5)
                    value_8 = value_7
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

_linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169 = False
def fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, local_t2p_l6682_aafc46307c_0, local_t2p_l6683_b152b96698_1):
    "Generated function: fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169"
    global _linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169 = True
    with state._heap.frame(state, (local_t2p_l6682_aafc46307c_0, local_t2p_l6683_b152b96698_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.node(local_t2p_l6682_aafc46307c_0, local_t2p_l6683_b152b96698_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6683_b152b96698_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l6683_b152b96698_1.get()
                    value_7 = local_t2p_l6682_aafc46307c_0.get()
                    _stmt_stack[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _stmt_stack[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _stmt_stack[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _stmt_stack[-1].append(value_10)
                    value_11 = len(value_10.cells)
                    value_12 = int(value_11) & ((1 << 64) - 1)
                    value_13 = float(value_12)
                    value_14 = value_6 >= value_13
                    value_5 = value_14
                value_15 = value_5
                if not value_5:
                    value_16 = local_t2p_l6683_b152b96698_1.get()
                    if 1.0 == 0.0:
                        value_17 = float('nan')
                    else:
                        try:
                            value_17 = math.fmod(value_16, 1.0)
                        except ValueError:
                            value_17 = float('nan')
                    value_18 = value_17 != 0.0
                    value_15 = value_18
                if value_15:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("t2p: CSS node is outside its original data")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_19)
                        _stmt_stack[-1].append(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l6682_aafc46307c_0.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = local_t2p_l6683_b152b96698_1.get()
                value_26 = value_25
                if math.isnan(value_26):
                    value_26 = 0
                elif math.isinf(value_26):
                    value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                else:
                    value_26 = int(value_26)
                value_27 = int(value_26) & ((1 << 64) - 1)
                if value_27 < 0 or value_27 >= len(value_24.cells):
                    raise PortableFault(1, None)
                value_28 = value_24.cells[value_27].get()
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2 = False
def fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, local_t2p_l6684_18d16735b1_0, local_t2p_l6685_7a15bd9b62_1, local_t2p_l6686_fc7ea91523_2) -> float:
    "Generated function: fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2"
    global _linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2 = True
    with state._heap.frame(state, (local_t2p_l6684_18d16735b1_0, local_t2p_l6685_7a15bd9b62_1, local_t2p_l6686_fc7ea91523_2,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.field(local_t2p_l6684_18d16735b1_0, local_t2p_l6685_7a15bd9b62_1, local_t2p_l6686_fc7ea91523_2)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6684_18d16735b1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6685_7a15bd9b62_1.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l6687_0688b68b63_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6687_0688b68b63_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l6687_0688b68b63_8
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = value_12 != "object"
                if value_13:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("t2p: CSS field requires original object syntax")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_14)
                        _stmt_stack[-1].append(value_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l6688_d77cc566c6_15 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_17 = local_t2p_l6688_d77cc566c6_15
                            value_18 = local_t2p_l6687_0688b68b63_8
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[4].get() if value_19._addressed & (1 << 4) else value_19._fields[4])
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_17 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l6687_0688b68b63_8
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                value_31 = local_t2p_l6688_d77cc566c6_15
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
                                local_t2p_l6689_59ec7e5a22_34 = value_34
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l6684_18d16735b1_0.get()
                                _stmt_stack[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                _stmt_stack[-1].append(value_37)
                                value_38 = (value_37._fields[0].get() if value_37._addressed & (1 << 0) else value_37._fields[0])
                                _stmt_stack[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l6689_59ec7e5a22_34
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
                                _stmt_stack[-1].append(value_43)
                                if value_43 is None:
                                    raise PortableFault(1, None)
                                value_44 = value_43.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = (value_44._fields[2].get() if value_44._addressed & (1 << 2) else value_44._fields[2])
                                value_46 = local_t2p_l6686_fc7ea91523_2.get()
                                value_47 = value_45 == value_46
                                if value_47:
                                    try:
                                        value_48 = local_t2p_l6689_59ec7e5a22_34
                                        return value_48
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
                                value_49 = local_t2p_l6688_d77cc566c6_15
                                value_50 = value_49 + 1.0
                                local_t2p_l6688_d77cc566c6_15 = value_50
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
                value_51 = -(1.0)
                return value_51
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

_linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35 = False
def fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, local_t2p_l6690_5d76ec3ee3_0, local_t2p_l6691_b15ed15c37_1) -> str:
    "Generated function: fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35"
    global _linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35 = True
    with state._heap.frame(state, (local_t2p_l6690_5d76ec3ee3_0, local_t2p_l6691_b15ed15c37_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.text(local_t2p_l6690_5d76ec3ee3_0, local_t2p_l6691_b15ed15c37_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6690_5d76ec3ee3_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6691_b15ed15c37_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l6692_6d98d546c8_7 = value_7
                _roots.scopes[-1].append(local_t2p_l6692_6d98d546c8_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l6692_6d98d546c8_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = value_11 != "string"
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: CSS text requires an original string")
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
                value_15 = local_t2p_l6692_6d98d546c8_7
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                return value_17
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

def fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, local_t2p_l6693_1568e2e876_0, local_t2p_l6694_e27c559b41_1, local_t2p_l6695_8aa007aaf4_2) -> str:
    "Generated function: fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d"
    with state._heap.frame(state, (local_t2p_l6693_1568e2e876_0, local_t2p_l6694_e27c559b41_1, local_t2p_l6695_8aa007aaf4_2,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.string(local_t2p_l6693_1568e2e876_0, local_t2p_l6694_e27c559b41_1, local_t2p_l6695_8aa007aaf4_2)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l6693_1568e2e876_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l6693_1568e2e876_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6694_e27c559b41_1.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6695_8aa007aaf4_2.get()
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_7, value_9, value_11)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, value_5, value_13)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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

_linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb = False
def fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, local_t2p_l6696_d76fa28eb7_0, local_t2p_l6697_ad0359b3fb_1):
    "Generated function: fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb"
    global _linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb = True
    with state._heap.frame(state, (local_t2p_l6696_d76fa28eb7_0, local_t2p_l6697_ad0359b3fb_1,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.items(local_t2p_l6696_d76fa28eb7_0, local_t2p_l6697_ad0359b3fb_1)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l6696_d76fa28eb7_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l6697_ad0359b3fb_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l6698_9dca06a8aa_7 = value_7
                _roots.scopes[-1].append(local_t2p_l6698_9dca06a8aa_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l6698_9dca06a8aa_7
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[0].get() if value_10._addressed & (1 << 0) else value_10._fields[0])
                value_12 = value_11 != "array"
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("t2p: CSS list requires original array syntax")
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
                value_15 = local_t2p_l6698_9dca06a8aa_7
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
                _roots.operands[0].append(value_17)
                return value_17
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
