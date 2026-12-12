# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_document_tasks_ts_JsBrows_e05294581f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363436663633373536643635366537343566373436313733366237333566373437335f7334613733343237323666373737333635373234343666363337353664363536653734353436313733366237333566333633393331"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_window_44ff7b02c8(self):
        return self._cell(0)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(1)

    @property
    def _slot_active_9687961165(self):
        return self._cell(2)

    @property
    def _slot_retired_5b720147b6(self):
        return self._cell(3)

_linked_fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9 = False
def fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9(state, local_t2p_l5820_02d32e081a_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9 = True
    with state._heap.frame(state, (local_t2p_l5820_02d32e081a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5820_02d32e081a_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p: original document task owner has retired")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_5)
                        _roots.operands[-1].append(value_6)
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5820_02d32e081a_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[2].get() if value_8._addressed & (1 << 2) else value_8._fields[2])
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: document scheduling requires original CSP/activity and session ownership")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_8cac8710b1 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_8cac8710b1(state, local_t2p_l5821_bd232b2ed3_0, local_t2p_l5822_aadebae360_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_8cac8710b1"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_8cac8710b1, unit_73e301235121, unit_8bbb157562b1, unit_e5097580a892
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_8cac8710b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_window_metadata_7341a0062d as unit_e5097580a892
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_8cac8710b1 = True
    with state._heap.frame(state, (local_t2p_l5821_bd232b2ed3_0, local_t2p_l5822_aadebae360_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l5821_bd232b2ed3_0.get()
                        value_4 = local_t2p_l5822_aadebae360_1.get()
                        value_5 = Type_t2p_rt_browser_document_tasks_ts_JsBrows_e05294581f(value_3, value_4, False, False)
                        local_t2p_l5823_b658080f79_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l5823_b658080f79_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l5824_36b44df07d_8 = _roots.bind(_Cell(value_8))
            try:
                value_10 = local_t2p_l5821_bd232b2ed3_0.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                local_t2p_l5825_46fb9f0040_13 = _roots.bind(_Cell(value_13))
            finally:
                _roots.heap.poll()
            try:
                value_15 = local_t2p_l5821_bd232b2ed3_0.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
                local_t2p_l5826_6f1f34fad7_17 = _roots.bind(_Cell(value_17))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_19 = local_t2p_l5825_46fb9f0040_13.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 != 6
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _Cell("t2p: document task owner requires its original Window")
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_22)
                        _roots.operands[-1].append(value_23)
                    try:
                        value_24 = local_t2p_l5824_36b44df07d_8.get()
                        _roots.operands[0].append(value_24)
                        return value_24
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5827_4b78e9688a_24 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_26 = local_t2p_l5827_4b78e9688a_24
                            value_27 = local_t2p_l5825_46fb9f0040_13.get()
                            if value_27.tag != 6:
                                raise PortableFault(1, None)
                            value_28 = value_27._read(0)
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = (value_29._fields[3].get() if value_29._addressed & (1 << 3) else value_29._fields[3])
                            if value_30 is None:
                                raise PortableFault(1, None)
                            value_31 = value_30.get()
                            value_32 = len(value_31.cells)
                            value_33 = int(value_32) & ((1 << 64) - 1)
                            value_34 = float(value_33)
                            value_35 = value_26 < value_34
                            value_36 = value_35
                        finally:
                            _roots.heap.poll()
                        if not value_36:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = local_t2p_l5825_46fb9f0040_13.get()
                                    if value_37.tag != 6:
                                        raise PortableFault(1, None)
                                    value_38 = value_37._read(0)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    value_40 = (value_39._fields[3].get() if value_39._addressed & (1 << 3) else value_39._fields[3])
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    value_42 = local_t2p_l5827_4b78e9688a_24
                                    value_43 = value_42
                                    if math.isnan(value_43):
                                        value_43 = 0
                                    elif math.isinf(value_43):
                                        value_43 = ((1 << 64) - 1) if value_43 > 0 else 0
                                    else:
                                        value_43 = int(value_43)
                                    value_44 = int(value_43) & ((1 << 64) - 1)
                                    if value_44 < 0 or value_44 >= len(value_41.cells):
                                        raise PortableFault(1, None)
                                    value_45 = value_41.cells[value_44].get()
                                    local_t2p_l5828_f2a03b68b7_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l5828_f2a03b68b7_45.get()
                                    _roots.operands[-1].append(value_47)
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    _roots.operands[-1].append(value_48)
                                    value_49 = (value_48._fields[0].get() if value_48._addressed & (1 << 0) else value_48._fields[0])
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _storage._read_tag_37f69ecb266d05(value_49, _roots.operands[-1])
                                    value_51 = value_50 == 4
                                    if value_51:
                                        def value_52():
                                            nonlocal local_t2p_l5827_4b78e9688a_24
                                            try:
                                                value_53 = local_t2p_l5828_f2a03b68b7_45.get()
                                                if value_53 is None:
                                                    raise PortableFault(1, None)
                                                value_54 = value_53.get()
                                                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                                                if value_55.tag != 4:
                                                    raise PortableFault(1, None)
                                                value_56 = value_55._read(0)
                                                local_t2p_l5829_e3c910705c_56 = value_56
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_58 = local_t2p_l5829_e3c910705c_56
                                                value_59 = value_58 == "setTimeout"
                                                value_60 = value_59
                                                if not value_59:
                                                    value_61 = local_t2p_l5829_e3c910705c_56
                                                    value_62 = value_61 == "setInterval"
                                                    value_60 = value_62
                                                value_63 = value_60
                                                if not value_60:
                                                    value_64 = local_t2p_l5829_e3c910705c_56
                                                    value_65 = value_64 == "queueMicrotask"
                                                    value_63 = value_65
                                                if value_63:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_66 = local_t2p_l5829_e3c910705c_56
                                                            value_67 = value_66 == "setTimeout"
                                                            if value_67:
                                                                value_69 = local_t2p_l5826_6f1f34fad7_17.get()
                                                                _roots.operands[-1].append(value_69)
                                                                if value_69 is None:
                                                                    raise PortableFault(1, None)
                                                                value_70 = value_69.get()
                                                                _roots.operands[-1].append(value_70)
                                                                value_71 = (value_70._fields[2].get() if value_70._addressed & (1 << 2) else value_70._fields[2])
                                                                _roots.operands[-1].append(value_71)
                                                                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                                                _roots.operands[-1].append(value_72)
                                                                value_68 = value_72
                                                            else:
                                                                value_73 = local_t2p_l5829_e3c910705c_56
                                                                value_74 = value_73 == "setInterval"
                                                                if value_74:
                                                                    value_76 = local_t2p_l5826_6f1f34fad7_17.get()
                                                                    _roots.operands[-1].append(value_76)
                                                                    if value_76 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_77 = value_76.get()
                                                                    _roots.operands[-1].append(value_77)
                                                                    value_78 = (value_77._fields[4].get() if value_77._addressed & (1 << 4) else value_77._fields[4])
                                                                    _roots.operands[-1].append(value_78)
                                                                    value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                                                                    _roots.operands[-1].append(value_79)
                                                                    value_75 = value_79
                                                                else:
                                                                    value_80 = local_t2p_l5826_6f1f34fad7_17.get()
                                                                    _roots.operands[-1].append(value_80)
                                                                    if value_80 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_81 = value_80.get()
                                                                    _roots.operands[-1].append(value_81)
                                                                    value_82 = (value_81._fields[6].get() if value_81._addressed & (1 << 6) else value_81._fields[6])
                                                                    _roots.operands[-1].append(value_82)
                                                                    value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                                                    _roots.operands[-1].append(value_83)
                                                                    value_75 = value_83
                                                                value_68 = value_75
                                                            local_t2p_l5830_ee36f742b8_83 = _roots.bind(_Cell(value_68))
                                                        with _roots.heap.statement_context:
                                                            value_85 = _roots.keep(None)
                                                            try:
                                                                value_87 = local_t2p_l5828_f2a03b68b7_45.get()
                                                                _roots.operands[-1].append(value_87)
                                                                if value_87 is None:
                                                                    raise PortableFault(1, None)
                                                                value_88 = value_87.get()
                                                                _roots.operands[-1].append(value_88)
                                                                value_86 = value_88
                                                            except PortableFault as value_89:
                                                                value_85 = value_89
                                                                value_86 = None
                                                            value_90 = local_t2p_l5829_e3c910705c_56
                                                            value_91 = _Cell(value_90)
                                                            _roots.operands[-1].append(value_91)
                                                            value_92 = _Cell(1.0)
                                                            _roots.operands[-1].append(value_92)
                                                            value_93 = local_t2p_l5829_e3c910705c_56
                                                            value_94 = "function " + value_93
                                                            value_95 = value_94 + "() { [native code] }"
                                                            value_96 = _Cell(value_95)
                                                            _roots.operands[-1].append(value_96)
                                                            value_97 = _Cell(False)
                                                            _roots.operands[-1].append(value_97)
                                                            value_98 = _Cell(True)
                                                            _roots.operands[-1].append(value_98)
                                                            value_99 = local_t2p_l5824_36b44df07d_8.get()
                                                            _roots.operands[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _roots.operands[-1].append(value_100)
                                                            value_101 = local_t2p_l5830_ee36f742b8_83.get()
                                                            _roots.operands[-1].append(value_101)
                                                            value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                                                            _roots.operands[-1].append(value_102)
                                                            value_103 = _Cell(value_102)
                                                            _roots.operands[-1].append(value_103)
                                                            def value_104(capture0, capture1):
                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                    return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                def clone():
                                                                    value_105 = capture0.get()
                                                                    value_106 = _Cell(value_105)
                                                                    value_107 = capture1.get()
                                                                    value_108 = _storage._copy_37f69ecb266d05(value_107, True)
                                                                    value_109 = _Cell(value_108)
                                                                    return value_104(value_106, value_109)
                                                                return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f), (state, capture0, capture1,))
                                                            value_110 = _roots.keep(value_104(value_100, value_103))
                                                            value_111 = _Cell(value_110)
                                                            _roots.operands[-1].append(value_111)
                                                            value_112 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_91, value_92, value_96, value_97, value_98, value_111)
                                                            _roots.operands[-1].append(value_112)
                                                            if value_85 is not None:
                                                                raise value_85
                                                            value_86._cell(1).value = _storage._store_37f69ecb266d05(value_86._cell(1).value, value_112)
                                                        try:
                                                            value_113 = None
                                                            try:
                                                                value_115 = local_t2p_l5828_f2a03b68b7_45.get()
                                                                if value_115 is None:
                                                                    raise PortableFault(1, None)
                                                                value_116 = value_115.get()
                                                                value_114 = value_116
                                                            except PortableFault as value_117:
                                                                value_113 = value_117
                                                                value_114 = None
                                                            if value_113 is not None:
                                                                raise value_113
                                                            value_114._cell(8).value = ""
                                                        finally:
                                                            _roots.heap.poll()
                                                else:
                                                    with _roots.heap.statement_context:
                                                        value_118 = local_t2p_l5829_e3c910705c_56
                                                        value_119 = value_118 == "closed"
                                                        if value_119:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_120 = _Cell("Window.global")
                                                                    _roots.operands[-1].append(value_120)
                                                                    value_121 = unit_e5097580a892.fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, value_120)
                                                                    _roots.operands[-1].append(value_121)
                                                                    local_t2p_l5831_f3e7e7b334_121 = _roots.bind(_Cell(value_121))
                                                                with _roots.heap.statement_context:
                                                                    try:
                                                                        local_t2p_l5832_782c15dc97_122 = 0.0
                                                                    finally:
                                                                        _roots.heap.poll()
                                                                    with _roots.heap.statement_context:
                                                                        while True:
                                                                            try:
                                                                                value_124 = local_t2p_l5832_782c15dc97_122
                                                                                value_125 = local_t2p_l5831_f3e7e7b334_121.get()
                                                                                if value_125 is None:
                                                                                    raise PortableFault(1, None)
                                                                                value_126 = value_125.get()
                                                                                value_127 = len(value_126.cells)
                                                                                value_128 = int(value_127) & ((1 << 64) - 1)
                                                                                value_129 = float(value_128)
                                                                                value_130 = value_124 < value_129
                                                                                value_131 = value_130
                                                                            finally:
                                                                                _roots.heap.poll()
                                                                            if not value_131:
                                                                                break
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_132 = local_t2p_l5831_f3e7e7b334_121.get()
                                                                                    _roots.operands[-1].append(value_132)
                                                                                    if value_132 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_133 = value_132.get()
                                                                                    _roots.operands[-1].append(value_133)
                                                                                    value_134 = local_t2p_l5832_782c15dc97_122
                                                                                    value_135 = _roots.keep(value_134)
                                                                                    if math.isnan(value_135):
                                                                                        value_135 = 0
                                                                                    elif math.isinf(value_135):
                                                                                        value_135 = ((1 << 64) - 1) if value_135 > 0 else 0
                                                                                    else:
                                                                                        value_135 = int(value_135)
                                                                                    value_136 = int(value_135) & ((1 << 64) - 1)
                                                                                    if value_136 < 0 or value_136 >= len(value_133.cells):
                                                                                        raise PortableFault(1, None)
                                                                                    value_137 = value_133.cells[value_136].get()
                                                                                    _roots.operands[-1].append(value_137)
                                                                                    if value_137 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_138 = value_137.get()
                                                                                    _roots.operands[-1].append(value_138)
                                                                                    value_139 = (value_138._fields[0].get() if value_138._addressed & (1 << 0) else value_138._fields[0])
                                                                                    value_140 = local_t2p_l5829_e3c910705c_56
                                                                                    value_141 = value_139 == value_140
                                                                                    if value_141:
                                                                                        def value_142():
                                                                                            nonlocal local_t2p_l5827_4b78e9688a_24, local_t2p_l5829_e3c910705c_56, local_t2p_l5832_782c15dc97_122
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_143 = local_t2p_l5831_f3e7e7b334_121.get()
                                                                                                    if value_143 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_144 = value_143.get()
                                                                                                    value_145 = local_t2p_l5832_782c15dc97_122
                                                                                                    value_146 = value_145
                                                                                                    if math.isnan(value_146):
                                                                                                        value_146 = 0
                                                                                                    elif math.isinf(value_146):
                                                                                                        value_146 = ((1 << 64) - 1) if value_146 > 0 else 0
                                                                                                    else:
                                                                                                        value_146 = int(value_146)
                                                                                                    value_147 = int(value_146) & ((1 << 64) - 1)
                                                                                                    if value_147 < 0 or value_147 >= len(value_144.cells):
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_148 = value_144.cells[value_147].get()
                                                                                                    local_t2p_l5833_5abdc201ee_148 = _roots.bind(_Cell(value_148))
                                                                                                finally:
                                                                                                    _roots.heap.poll()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_150 = local_t2p_l5833_5abdc201ee_148.get()
                                                                                                    _roots.operands[-1].append(value_150)
                                                                                                    if value_150 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_151 = value_150.get()
                                                                                                    _roots.operands[-1].append(value_151)
                                                                                                    value_152 = (value_151._fields[5].get() if value_151._addressed & (1 << 5) else value_151._fields[5])
                                                                                                    value_153 = _roots.keep(not (value_152))
                                                                                                    value_154 = value_153
                                                                                                    if not value_153:
                                                                                                        value_155 = local_t2p_l5833_5abdc201ee_148.get()
                                                                                                        _roots.operands[-1].append(value_155)
                                                                                                        if value_155 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_156 = value_155.get()
                                                                                                        _roots.operands[-1].append(value_156)
                                                                                                        value_157 = (value_156._fields[10].get() if value_156._addressed & (1 << 10) else value_156._fields[10])
                                                                                                        value_158 = value_157 == ""
                                                                                                        value_154 = value_158
                                                                                                    if value_154:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_159 = _Cell("t2p: original closed descriptor is missing")
                                                                                                            _roots.operands[-1].append(value_159)
                                                                                                            value_160 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_159)
                                                                                                            _roots.operands[-1].append(value_160)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_161 = local_t2p_l5824_36b44df07d_8.get()
                                                                                                            _roots.operands[-1].append(value_161)
                                                                                                            raise _Return(value_161)
                                                                                                    else:
                                                                                                        pass
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_162 = _roots.keep(None)
                                                                                                    try:
                                                                                                        value_164 = local_t2p_l5828_f2a03b68b7_45.get()
                                                                                                        _roots.operands[-1].append(value_164)
                                                                                                        if value_164 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_165 = value_164.get()
                                                                                                        _roots.operands[-1].append(value_165)
                                                                                                        value_163 = value_165
                                                                                                    except PortableFault as value_166:
                                                                                                        value_162 = value_166
                                                                                                        value_163 = None
                                                                                                    value_167 = local_t2p_l5833_5abdc201ee_148.get()
                                                                                                    _roots.operands[-1].append(value_167)
                                                                                                    if value_167 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_168 = value_167.get()
                                                                                                    _roots.operands[-1].append(value_168)
                                                                                                    value_169 = (value_168._fields[8].get() if value_168._addressed & (1 << 8) else value_168._fields[8])
                                                                                                    value_170 = _Cell(value_169)
                                                                                                    _roots.operands[-1].append(value_170)
                                                                                                    value_171 = local_t2p_l5833_5abdc201ee_148.get()
                                                                                                    _roots.operands[-1].append(value_171)
                                                                                                    if value_171 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_172 = value_171.get()
                                                                                                    _roots.operands[-1].append(value_172)
                                                                                                    value_173 = (value_172._fields[9].get() if value_172._addressed & (1 << 9) else value_172._fields[9])
                                                                                                    value_174 = _Cell(value_173)
                                                                                                    _roots.operands[-1].append(value_174)
                                                                                                    value_175 = local_t2p_l5833_5abdc201ee_148.get()
                                                                                                    _roots.operands[-1].append(value_175)
                                                                                                    if value_175 is None:
                                                                                                        raise PortableFault(1, None)
                                                                                                    value_176 = value_175.get()
                                                                                                    _roots.operands[-1].append(value_176)
                                                                                                    value_177 = (value_176._fields[10].get() if value_176._addressed & (1 << 10) else value_176._fields[10])
                                                                                                    value_178 = _Cell(value_177)
                                                                                                    _roots.operands[-1].append(value_178)
                                                                                                    value_179 = _Cell(False)
                                                                                                    _roots.operands[-1].append(value_179)
                                                                                                    value_180 = _Cell(True)
                                                                                                    _roots.operands[-1].append(value_180)
                                                                                                    value_181 = local_t2p_l5824_36b44df07d_8.get()
                                                                                                    _roots.operands[-1].append(value_181)
                                                                                                    value_182 = _Cell(value_181)
                                                                                                    _roots.operands[-1].append(value_182)
                                                                                                    value_183 = local_t2p_l5825_46fb9f0040_13.get()
                                                                                                    _roots.operands[-1].append(value_183)
                                                                                                    value_184 = _storage._copy_37f69ecb266d05(value_183, False)
                                                                                                    _roots.operands[-1].append(value_184)
                                                                                                    value_185 = _Cell(value_184)
                                                                                                    _roots.operands[-1].append(value_185)
                                                                                                    def value_186(capture0, capture1):
                                                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                                                            return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                                        def clone():
                                                                                                            value_187 = capture0.get()
                                                                                                            value_188 = _Cell(value_187)
                                                                                                            value_189 = capture1.get()
                                                                                                            value_190 = _storage._copy_37f69ecb266d05(value_189, True)
                                                                                                            value_191 = _Cell(value_190)
                                                                                                            return value_186(value_188, value_191)
                                                                                                        return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861), (state, capture0, capture1,))
                                                                                                    value_192 = _roots.keep(value_186(value_182, value_185))
                                                                                                    value_193 = _Cell(value_192)
                                                                                                    _roots.operands[-1].append(value_193)
                                                                                                    value_194 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_170, value_174, value_178, value_179, value_180, value_193)
                                                                                                    _roots.operands[-1].append(value_194)
                                                                                                    if value_162 is not None:
                                                                                                        raise value_162
                                                                                                    value_163._cell(2).value = _storage._store_37f69ecb266d05(value_163._cell(2).value, value_194)
                                                                                                try:
                                                                                                    value_195 = None
                                                                                                    try:
                                                                                                        value_197 = local_t2p_l5828_f2a03b68b7_45.get()
                                                                                                        if value_197 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_198 = value_197.get()
                                                                                                        value_196 = value_198
                                                                                                    except PortableFault as value_199:
                                                                                                        value_195 = value_199
                                                                                                        value_196 = None
                                                                                                    if value_195 is not None:
                                                                                                        raise value_195
                                                                                                    value_196._cell(8).value = ""
                                                                                                finally:
                                                                                                    _roots.heap.poll()
                                                                                        value_142()
                                                                                    else:
                                                                                        pass
                                                                            except _Continue:
                                                                                pass
                                                                            except _Break:
                                                                                break
                                                                            try:
                                                                                try:
                                                                                    value_200 = local_t2p_l5832_782c15dc97_122
                                                                                    value_201 = value_200 + 1.0
                                                                                    local_t2p_l5832_782c15dc97_122 = value_201
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                            except _Continue:
                                                                                continue
                                                                            except _Break:
                                                                                break
                                                        else:
                                                            pass
                                        value_52()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_202 = local_t2p_l5827_4b78e9688a_24
                                value_203 = value_202 + 1.0
                                local_t2p_l5827_4b78e9688a_24 = value_203
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_204 = local_t2p_l5824_36b44df07d_8.get()
                _roots.operands[0].append(value_204)
                return value_204
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c82effb6f1 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_c82effb6f1(state, local_t2p_l5834_7ee352d972_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_c82effb6f1"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c82effb6f1, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c82effb6f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_c82effb6f1 = True
    with state._heap.frame(state, (local_t2p_l5834_7ee352d972_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5834_7ee352d972_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l5834_7ee352d972_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                    value_5 = value_8
                if value_5:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: document task activation requires a fresh live owner")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    value_13 = local_t2p_l5834_7ee352d972_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[4].get() if value_16._addressed & (1 << 4) else value_16._fields[4])
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_12 = value_20
                except PortableFault as value_21:
                    value_11 = value_21
                    value_12 = None
                value_22 = local_t2p_l5834_7ee352d972_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737(state, capture0, _Cell(argument1))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        return value_24(value_26)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737), (state, capture0,))
                value_27 = _roots.keep(value_24(value_23))
                if value_11 is not None:
                    raise value_11
                value_12._cell(0).value = value_27
            try:
                value_28 = None
                try:
                    value_30 = local_t2p_l5834_7ee352d972_0.get()
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    value_29 = value_31
                except PortableFault as value_32:
                    value_28 = value_32
                    value_29 = None
                if value_28 is not None:
                    raise value_28
                value_29._cell(2).value = True
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_7efdd57287(state, local_t2p_l5835_fd032db84b_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_7efdd57287"
    with state._heap.frame(state, (local_t2p_l5835_fd032db84b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5835_fd032db84b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l5835_fd032db84b_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l5835_fd032db84b_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a(state, capture0)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_16 = value_9.invoke(value_15)
                _roots.operands[-1].append(value_16)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_2344d7af89(state, local_t2p_l5836_01c47a89cf_0) -> bool:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_2344d7af89"
    with state._heap.frame(state, (local_t2p_l5836_01c47a89cf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5836_01c47a89cf_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9(state, value_3)
            try:
                local_t2p_l5837_74888d1b07_4 = _roots.bind(_Cell(False))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_6 = local_t2p_l5836_01c47a89cf_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[1].get() if value_7._addressed & (1 << 1) else value_7._fields[1])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[6].get() if value_9._addressed & (1 << 6) else value_9._fields[6])
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l5836_01c47a89cf_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _roots.keep(local_t2p_l5837_74888d1b07_4)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad(state, capture0, capture1)
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_15(value_17, value_19)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad), (state, capture0, capture1,))
                value_20 = _roots.keep(value_15(value_12, value_14))
                if value_10 is None:
                    raise PortableFault(1, None)
                value_21 = value_10.invoke(value_20)
                _roots.operands[-1].append(value_21)
            try:
                value_22 = local_t2p_l5837_74888d1b07_4.get()
                return value_22
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_document_tasks_ts_jsBrows_fb8e4a722e(state, local_t2p_l5838_e8c518ebb5_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_fb8e4a722e"
    with state._heap.frame(state, (local_t2p_l5838_e8c518ebb5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5838_e8c518ebb5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l5838_e8c518ebb5_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[6].get() if value_8._addressed & (1 << 6) else value_8._fields[6])
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l5838_e8c518ebb5_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0):
                    def invoke():
                        return fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21(state, capture0)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21, invoke, clone, state._function_code(fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                if value_9 is None:
                    raise PortableFault(1, None)
                value_16 = value_9.invoke(value_15)
                _roots.operands[-1].append(value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_85563a8c36 = False
def fn_t2p_rt_browser_document_tasks_ts_jsBrows_85563a8c36(state, local_t2p_l5839_4cadc41739_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_jsBrows_85563a8c36"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_85563a8c36, unit_c5781308b4b8
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_85563a8c36:
        from pcc_web.runtime.units.runtime_source import browser_timers_d7ba4cf44c as unit_c5781308b4b8
        _linked_fn_t2p_rt_browser_document_tasks_ts_jsBrows_85563a8c36 = True
    with state._heap.frame(state, (local_t2p_l5839_4cadc41739_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5839_4cadc41739_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[3].get() if value_3._addressed & (1 << 3) else value_3._fields[3])
                if value_4:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_5 = None
                try:
                    value_7 = local_t2p_l5839_4cadc41739_0.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                if value_5 is not None:
                    raise value_5
                value_6._cell(3).value = True
            finally:
                _roots.heap.poll()
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l5839_4cadc41739_0.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                if value_10 is not None:
                    raise value_10
                value_11._cell(2).value = False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_15 = local_t2p_l5839_4cadc41739_0.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
                _roots.operands[-1].append(value_17)
                if value_17 is None:
                    raise PortableFault(1, None)
                value_18 = value_17.get()
                _roots.operands[-1].append(value_18)
                value_19 = (value_18._fields[4].get() if value_18._addressed & (1 << 4) else value_18._fields[4])
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_c5781308b4b8.fn_t2p_rt_browser_timers_ts_jsBrowserTimers_dc248a899b(state, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f(state, local_t2p_l5840_022cf891bf_0, local_t2p_l5841_318bec945d_1, local_t2p_l5842_43230ad2f1_2, local_t2p_l5843_02872cac8e_3, local_t2p_l5844_4336b60786_4, local_t2p_l5845_d958a9cfb4_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_568fad154f = True
    with state._heap.frame(state, (local_t2p_l5840_022cf891bf_0, local_t2p_l5841_318bec945d_1, local_t2p_l5842_43230ad2f1_2, local_t2p_l5843_02872cac8e_3, local_t2p_l5844_4336b60786_4, local_t2p_l5845_d958a9cfb4_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5840_022cf891bf_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[3].get() if value_8._addressed & (1 << 3) else value_8._fields[3])
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l5840_022cf891bf_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = fn_t2p_rt_browser_document_tasks_ts_active__bef9e3f9d9(state, value_12)
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l5841_318bec945d_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l5844_4336b60786_4.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l5845_d958a9cfb4_5.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_16, value_19, value_21)
                _roots.operands[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861(state, local_t2p_l5846_b8ca01a392_0, local_t2p_l5847_231e7e6068_1, local_t2p_l5848_02400780fb_2, local_t2p_l5849_16a9840a0b_3, local_t2p_l5850_e281362635_4, local_t2p_l5851_0cbd94409f_5):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861, unit_232313f05355, unit_ac2a4879f67a, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_711c5dc861 = True
    with state._heap.frame(state, (local_t2p_l5846_b8ca01a392_0, local_t2p_l5847_231e7e6068_1, local_t2p_l5848_02400780fb_2, local_t2p_l5849_16a9840a0b_3, local_t2p_l5850_e281362635_4, local_t2p_l5851_0cbd94409f_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5850_e281362635_4.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                value_9 = value_8 != 0
                value_10 = value_9
                if value_9:
                    value_11 = local_t2p_l5850_e281362635_4.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._read_tag_37f69ecb266d05(value_11, _roots.operands[-1])
                    value_13 = value_12 != 1
                    value_10 = value_13
                value_14 = value_10
                if value_10:
                    value_15 = local_t2p_l5850_e281362635_4.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                    _roots.operands[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _roots.operands[-1].append(value_17)
                    value_18 = local_t2p_l5847_231e7e6068_1.get()
                    _roots.operands[-1].append(value_18)
                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                    _roots.operands[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _roots.operands[-1].append(value_20)
                    value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_17, value_20)
                    value_22 = _roots.keep(not (value_21))
                    value_14 = value_22
                if value_14:
                    with _roots.heap.statement_context:
                        value_23 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_23)
                        _roots.operands[-1].append(value_24)
                        _roots.operands[0].append(value_24)
                        return value_24
                else:
                    pass
            with _roots.heap.statement_context:
                value_25 = local_t2p_l5846_b8ca01a392_0.get()
                _roots.operands[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _roots.operands[-1].append(value_26)
                value_27 = (value_26._fields[3].get() if value_26._addressed & (1 << 3) else value_26._fields[3])
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737(state, local_t2p_l5852_90da4a19df_0, local_t2p_l5853_3fe70db058_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_dfd47d3737 = True
    with state._heap.frame(state, (local_t2p_l5852_90da4a19df_0, local_t2p_l5853_3fe70db058_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5852_90da4a19df_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[3].get() if value_4._addressed & (1 << 3) else value_4._fields[3])
                if value_5:
                    with _roots.heap.statement_context:
                        value_6 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_6)
                        _roots.operands[0].append(value_6)
                        return value_6
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = local_t2p_l5852_90da4a19df_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l5853_3fe70db058_1.get()
                _roots.operands[-1].append(value_12)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_13 = value_11.invoke(value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a(state, local_t2p_l5854_27ab5dedd6_0):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a, unit_84ec445782d0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_9c22dddc1a = True
    with state._heap.frame(state, (local_t2p_l5854_27ab5dedd6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5854_27ab5dedd6_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerCheckpoint__d400ce6aa4(state, value_9)
            with _roots.heap.statement_context:
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad(state, local_t2p_l5855_fb4901e170_0, local_t2p_l5856_0dba86c790_1):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad, unit_84ec445782d0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_646d2a11ad = True
    with state._heap.frame(state, (local_t2p_l5855_fb4901e170_0, local_t2p_l5856_0dba86c790_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l5856_0dba86c790_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l5855_fb4901e170_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerTurn_10019__a99bf04e17(state, value_11)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_3.value = value_12
            with _roots.heap.statement_context:
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21 = False
def fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21(state, local_t2p_l5857_3fdb139e60_0):
    "Generated function: fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21"
    global _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21, unit_84ec445782d0, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21:
        from pcc_js.runtime.units.runtime_source import timer_tasks_a703d78103 as unit_84ec445782d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_document_tasks_ts_t2p_sta_2da6becb21 = True
    with state._heap.frame(state, (local_t2p_l5857_3fdb139e60_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l5857_3fdb139e60_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_84ec445782d0.fn_t2p_rt_timer_tasks_ts_jsTimerRun_10818___63aaf62478(state, value_9)
            with _roots.heap.statement_context:
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
