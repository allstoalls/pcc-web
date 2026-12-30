# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1 = False
def fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1(state, local_t2p_l139_5521bc3a57_0) -> None:
    "Generated function: fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1"
    global _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1, unit_2df50d0e8abb, unit_ac73ed8aef22, unit_bc6bfd611a40, unit_f0520b472821
    if not _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1:
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740.functions import part_1 as unit_2df50d0e8abb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source.browser_document_owner_9302bd9740 import types as unit_f0520b472821
        _linked_fn_t2p_rt_browser_document_owner_ts_jsBrows_5a049713f1 = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_2 = local_t2p_l139_5521bc3a57_0.get()
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                value_4 = (value_3._fields[14].get() if value_3._addressed & (1 << 14) else value_3._fields[14])
                local_t2p_l140_e536a2cffc_4 = _roots.bind(_Cell(value_4))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = _Vector([], 0)
                        local_t2p_l141_870182163f_6 = _roots.bind(_Cell(value_6))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = _roots.keep(local_t2p_l141_870182163f_6)
                    value_9 = value_8
                local_t2p_l142_7614050236_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[13].get() if value_12._addressed & (1 << 13) else value_12._fields[13])
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[7].get() if value_14._addressed & (1 << 7) else value_14._fields[7])
                value_16 = value_15
                if not value_15:
                    value_17 = local_t2p_l140_e536a2cffc_4.get()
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
                    value_21 = len(value_20.cells)
                    value_22 = int(value_21) & ((1 << 64) - 1)
                    value_23 = float(value_22)
                    value_24 = value_23 == 0.0
                    value_16 = value_24
                if value_16:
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
                value_25 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[15].get() if value_26._addressed & (1 << 15) else value_26._fields[15])
                _stmt_stack[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _stmt_stack[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _stmt_stack[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l143_6d81c35155_30 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_32 = local_t2p_l143_6d81c35155_30
                            value_33 = local_t2p_l140_e536a2cffc_4.get()
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_34 = value_33.get()
                            value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            value_37 = len(value_36.cells)
                            value_38 = int(value_37) & ((1 << 64) - 1)
                            value_39 = float(value_38)
                            value_40 = value_32 < value_39
                            value_41 = value_40
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_41:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l140_e536a2cffc_4.get()
                                    if value_42 is None:
                                        raise PortableFault(1, None)
                                    value_43 = value_42.get()
                                    value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    value_46 = local_t2p_l143_6d81c35155_30
                                    value_47 = value_46
                                    if math.isnan(value_47):
                                        value_47 = 0
                                    elif math.isinf(value_47):
                                        value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                    else:
                                        value_47 = int(value_47)
                                    value_48 = int(value_47) & ((1 << 64) - 1)
                                    if value_48 < 0 or value_48 >= len(value_45.cells):
                                        raise PortableFault(1, None)
                                    value_49 = value_45.cells[value_48].get()
                                    local_t2p_l144_afba9a0f90_49 = _roots.bind(_Cell(value_49))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_51 = _Vector([], 0)
                                            local_t2p_l145_0cd52f4c23_51 = _roots.bind(_Cell(value_51))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_53 = _roots.keep(local_t2p_l145_0cd52f4c23_51)
                                        value_54 = value_53
                                    local_t2p_l146_e0c98ecf34_54 = _roots.bind(_Cell(value_54))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l147_f90dc91665_55 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_57 = local_t2p_l147_f90dc91665_55
                                                value_58 = local_t2p_l144_afba9a0f90_49.get()
                                                if value_58 is None:
                                                    raise PortableFault(1, None)
                                                value_59 = value_58.get()
                                                value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                                                if value_60 is None:
                                                    raise PortableFault(1, None)
                                                value_61 = value_60.get()
                                                value_62 = len(value_61.cells)
                                                value_63 = int(value_62) & ((1 << 64) - 1)
                                                value_64 = float(value_63)
                                                value_65 = value_57 < value_64
                                                value_66 = value_65
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_66:
                                                break
                                            try:
                                                def value_67():
                                                    nonlocal local_t2p_l143_6d81c35155_30, local_t2p_l147_f90dc91665_55
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_68 = local_t2p_l144_afba9a0f90_49.get()
                                                            if value_68 is None:
                                                                raise PortableFault(1, None)
                                                            value_69 = value_68.get()
                                                            value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                                                            if value_70 is None:
                                                                raise PortableFault(1, None)
                                                            value_71 = value_70.get()
                                                            value_72 = local_t2p_l147_f90dc91665_55
                                                            value_73 = value_72
                                                            if math.isnan(value_73):
                                                                value_73 = 0
                                                            elif math.isinf(value_73):
                                                                value_73 = ((1 << 64) - 1) if value_73 > 0 else 0
                                                            else:
                                                                value_73 = int(value_73)
                                                            value_74 = int(value_73) & ((1 << 64) - 1)
                                                            if value_74 < 0 or value_74 >= len(value_71.cells):
                                                                raise PortableFault(1, None)
                                                            value_75 = value_71.cells[value_74].get()
                                                            local_t2p_l148_6d4368a803_75 = value_75
                                                            _roots.scopes[-1].append(local_t2p_l148_6d4368a803_75)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_77 = local_t2p_l139_5521bc3a57_0.get()
                                                            _stmt_stack[-1].append(value_77)
                                                            if value_77 is None:
                                                                raise PortableFault(1, None)
                                                            value_78 = value_77.get()
                                                            _stmt_stack[-1].append(value_78)
                                                            value_79 = (value_78._fields[15].get() if value_78._addressed & (1 << 15) else value_78._fields[15])
                                                            _stmt_stack[-1].append(value_79)
                                                            if value_79 is None:
                                                                raise PortableFault(1, None)
                                                            value_80 = value_79.get()
                                                            _stmt_stack[-1].append(value_80)
                                                            value_81 = (value_80._fields[1].get() if value_80._addressed & (1 << 1) else value_80._fields[1])
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = local_t2p_l148_6d4368a803_75
                                                            if value_82 is None:
                                                                raise PortableFault(1, None)
                                                            value_83 = value_82.get()
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = (value_83._fields[0].get() if value_83._addressed & (1 << 0) else value_83._fields[0])
                                                            if value_81 is None:
                                                                raise PortableFault(1, None)
                                                            value_85 = value_81.invoke(value_84)
                                                            _stmt_stack[-1].append(value_85)
                                                            local_t2p_l149_a3697c3e83_85 = value_85
                                                            _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_85)
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l149_a3697c3e83_85
                                                            if value_87 is None:
                                                                raise PortableFault(1, None)
                                                            value_88 = value_87.get()
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = len(value_88.cells)
                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                            value_91 = float(value_90)
                                                            value_92 = value_91 != 1.0
                                                            if value_92:
                                                                with _roots.heap.statement_context:
                                                                    value_93 = local_t2p_l139_5521bc3a57_0.get()
                                                                    _stmt_stack[-1].append(value_93)
                                                                    if value_93 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_94 = value_93.get()
                                                                    _stmt_stack[-1].append(value_94)
                                                                    value_95 = (value_94._fields[1].get() if value_94._addressed & (1 << 1) else value_94._fields[1])
                                                                    _stmt_stack[-1].append(value_95)
                                                                    if value_95 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_96 = value_95.get()
                                                                    _stmt_stack[-1].append(value_96)
                                                                    value_97 = (value_96._fields[0].get() if value_96._addressed & (1 << 0) else value_96._fields[0])
                                                                    _stmt_stack[-1].append(value_97)
                                                                    value_98 = _Cell(value_97)
                                                                    _stmt_stack[-1].append(value_98)
                                                                    value_99 = local_t2p_l148_6d4368a803_75
                                                                    if value_99 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_100 = value_99.get()
                                                                    _stmt_stack[-1].append(value_100)
                                                                    value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                                                                    value_102 = _Cell(value_101)
                                                                    _stmt_stack[-1].append(value_102)
                                                                    value_103 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_98, value_102)
                                                                    _stmt_stack[-1].append(value_103)
                                                                    if value_103 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_104 = value_103.get()
                                                                    _stmt_stack[-1].append(value_104)
                                                                    value_105 = (value_104._fields[2].get() if value_104._addressed & (1 << 2) else value_104._fields[2])
                                                                    value_106 = "t2p: resize target requires measured CSS boxes: " + value_105
                                                                    value_107 = value_106 + " at "
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_108 = local_t2p_l148_6d4368a803_75
                                                                            if value_108 is None:
                                                                                raise PortableFault(1, None)
                                                                            value_109 = value_108.get()
                                                                            value_110 = (value_109._fields[0].get() if value_109._addressed & (1 << 0) else value_109._fields[0])
                                                                            local_t2p_l150_e87f8ce08f_110 = value_110
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_112 = local_t2p_l150_e87f8ce08f_110
                                                                        value_113 = value_112 == 0.0
                                                                        if value_113:
                                                                            value_114 = "0"
                                                                        else:
                                                                            value_115 = local_t2p_l150_e87f8ce08f_110
                                                                            value_116 = _roots.keep(_t2p_float_text(value_115, 64, "Decimal"))
                                                                            value_114 = value_116
                                                                        value_117 = _roots.keep(value_114)
                                                                    value_118 = value_107 + value_117
                                                                    value_119 = _Cell(value_118)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFault_114768____9e60f5d33d(state, value_119)
                                                                    _stmt_stack[-1].append(value_120)
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(None)
                                                            else:
                                                                pass
                                                        try:
                                                            value_121 = local_t2p_l149_a3697c3e83_85
                                                            if value_121 is None:
                                                                raise PortableFault(1, None)
                                                            value_122 = value_121.get()
                                                            value_123 = 0.0
                                                            if math.isnan(value_123):
                                                                value_123 = 0
                                                            elif math.isinf(value_123):
                                                                value_123 = ((1 << 64) - 1) if value_123 > 0 else 0
                                                            else:
                                                                value_123 = int(value_123)
                                                            value_124 = int(value_123) & ((1 << 64) - 1)
                                                            if value_124 < 0 or value_124 >= len(value_122.cells):
                                                                raise PortableFault(1, None)
                                                            value_125 = value_122.cells[value_124].get()
                                                            local_t2p_l151_9fc4f6207a_125 = value_125
                                                            _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_125)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_127 = local_t2p_l148_6d4368a803_75
                                                            if value_127 is None:
                                                                raise PortableFault(1, None)
                                                            value_128 = value_127.get()
                                                            value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                                            value_130 = value_129 == "border-box"
                                                            local_t2p_l152_3241db987f_130 = value_130
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_132 = local_t2p_l148_6d4368a803_75
                                                            if value_132 is None:
                                                                raise PortableFault(1, None)
                                                            value_133 = value_132.get()
                                                            value_134 = (value_133._fields[1].get() if value_133._addressed & (1 << 1) else value_133._fields[1])
                                                            value_135 = value_134 == "device-pixel-content-box"
                                                            local_t2p_l153_32630c5be0_135 = value_135
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_137 = local_t2p_l152_3241db987f_130
                                                            if value_137:
                                                                value_139 = local_t2p_l151_9fc4f6207a_125
                                                                if value_139 is None:
                                                                    raise PortableFault(1, None)
                                                                value_140 = value_139.get()
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = (value_140._fields[2].get() if value_140._addressed & (1 << 2) else value_140._fields[2])
                                                                value_138 = value_141
                                                            else:
                                                                value_142 = local_t2p_l153_32630c5be0_135
                                                                if value_142:
                                                                    value_144 = local_t2p_l151_9fc4f6207a_125
                                                                    if value_144 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_145 = value_144.get()
                                                                    _stmt_stack[-1].append(value_145)
                                                                    value_146 = (value_145._fields[13].get() if value_145._addressed & (1 << 13) else value_145._fields[13])
                                                                    value_143 = value_146
                                                                else:
                                                                    value_147 = local_t2p_l151_9fc4f6207a_125
                                                                    if value_147 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_148 = value_147.get()
                                                                    _stmt_stack[-1].append(value_148)
                                                                    value_149 = (value_148._fields[9].get() if value_148._addressed & (1 << 9) else value_148._fields[9])
                                                                    value_143 = value_149
                                                                value_138 = value_143
                                                            local_t2p_l154_d6377fcd0c_149 = value_138
                                                        with _roots.heap.statement_context:
                                                            value_151 = local_t2p_l152_3241db987f_130
                                                            if value_151:
                                                                value_153 = local_t2p_l151_9fc4f6207a_125
                                                                if value_153 is None:
                                                                    raise PortableFault(1, None)
                                                                value_154 = value_153.get()
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = (value_154._fields[3].get() if value_154._addressed & (1 << 3) else value_154._fields[3])
                                                                value_152 = value_155
                                                            else:
                                                                value_156 = local_t2p_l153_32630c5be0_135
                                                                if value_156:
                                                                    value_158 = local_t2p_l151_9fc4f6207a_125
                                                                    if value_158 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_159 = value_158.get()
                                                                    _stmt_stack[-1].append(value_159)
                                                                    value_160 = (value_159._fields[14].get() if value_159._addressed & (1 << 14) else value_159._fields[14])
                                                                    value_157 = value_160
                                                                else:
                                                                    value_161 = local_t2p_l151_9fc4f6207a_125
                                                                    if value_161 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_162 = value_161.get()
                                                                    _stmt_stack[-1].append(value_162)
                                                                    value_163 = (value_162._fields[10].get() if value_162._addressed & (1 << 10) else value_162._fields[10])
                                                                    value_157 = value_163
                                                                value_152 = value_157
                                                            local_t2p_l155_a896252f35_163 = value_152
                                                        with _roots.heap.statement_context:
                                                            value_165 = local_t2p_l154_d6377fcd0c_149
                                                            value_166 = local_t2p_l148_6d4368a803_75
                                                            if value_166 is None:
                                                                raise PortableFault(1, None)
                                                            value_167 = value_166.get()
                                                            _stmt_stack[-1].append(value_167)
                                                            value_168 = (value_167._fields[2].get() if value_167._addressed & (1 << 2) else value_167._fields[2])
                                                            value_169 = value_165 == value_168
                                                            value_170 = value_169
                                                            if value_169:
                                                                value_171 = local_t2p_l155_a896252f35_163
                                                                value_172 = local_t2p_l148_6d4368a803_75
                                                                if value_172 is None:
                                                                    raise PortableFault(1, None)
                                                                value_173 = value_172.get()
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = (value_173._fields[3].get() if value_173._addressed & (1 << 3) else value_173._fields[3])
                                                                value_175 = value_171 == value_174
                                                                value_170 = value_175
                                                            if value_170:
                                                                with _roots.heap.statement_context:
                                                                    raise _Continue()
                                                            else:
                                                                pass
                                                        try:
                                                            value_176 = None
                                                            try:
                                                                value_178 = local_t2p_l148_6d4368a803_75
                                                                if value_178 is None:
                                                                    raise PortableFault(1, None)
                                                                value_179 = value_178.get()
                                                                value_177 = value_179
                                                            except PortableFault as value_180:
                                                                value_176 = value_180
                                                                value_177 = None
                                                            value_181 = local_t2p_l154_d6377fcd0c_149
                                                            if value_176 is not None:
                                                                raise value_176
                                                            value_177._cell(2).value = value_181
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        try:
                                                            value_182 = None
                                                            try:
                                                                value_184 = local_t2p_l148_6d4368a803_75
                                                                if value_184 is None:
                                                                    raise PortableFault(1, None)
                                                                value_185 = value_184.get()
                                                                value_183 = value_185
                                                            except PortableFault as value_186:
                                                                value_182 = value_186
                                                                value_183 = None
                                                            value_187 = local_t2p_l155_a896252f35_163
                                                            if value_182 is not None:
                                                                raise value_182
                                                            value_183._cell(3).value = value_187
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_188 = local_t2p_l146_e0c98ecf34_54.get()
                                                            _stmt_stack[-1].append(value_188)
                                                            if value_188 is None:
                                                                raise PortableFault(1, None)
                                                            value_189 = value_188.get()
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = local_t2p_l140_e536a2cffc_4.get()
                                                            _stmt_stack[-1].append(value_190)
                                                            if value_190 is None:
                                                                raise PortableFault(1, None)
                                                            value_191 = value_190.get()
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = (value_191._fields[1].get() if value_191._addressed & (1 << 1) else value_191._fields[1])
                                                            _stmt_stack[-1].append(value_192)
                                                            value_193 = local_t2p_l148_6d4368a803_75
                                                            if value_193 is None:
                                                                raise PortableFault(1, None)
                                                            value_194 = value_193.get()
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = (value_194._fields[0].get() if value_194._addressed & (1 << 0) else value_194._fields[0])
                                                            value_196 = local_t2p_l151_9fc4f6207a_125
                                                            if value_192 is None:
                                                                raise PortableFault(1, None)
                                                            value_197 = value_192.invoke(value_195, value_196)
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = value_189.capacity
                                                            try:
                                                                value_189.cells.append(_Cell(value_197))
                                                                value_199 = len(value_189.cells)
                                                                value_189.capacity = value_198 if value_199 <= value_198 else max(value_199, max(1, value_198 * 2))
                                                                if value_189.capacity != value_198:
                                                                    value_189.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                value_67()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_200():
                                                    nonlocal local_t2p_l143_6d81c35155_30, local_t2p_l147_f90dc91665_55
                                                    try:
                                                        value_201 = local_t2p_l147_f90dc91665_55
                                                        value_202 = value_201 + 1.0
                                                        local_t2p_l147_f90dc91665_55 = value_202
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_200()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_203 = local_t2p_l146_e0c98ecf34_54.get()
                                    _stmt_stack[-1].append(value_203)
                                    if value_203 is None:
                                        raise PortableFault(1, None)
                                    value_204 = value_203.get()
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = len(value_204.cells)
                                    value_206 = int(value_205) & ((1 << 64) - 1)
                                    value_207 = float(value_206)
                                    value_208 = value_207 > 0.0
                                    if value_208:
                                        def value_209():
                                            nonlocal local_t2p_l143_6d81c35155_30
                                            with _roots.heap.statement_context:
                                                value_210 = local_t2p_l142_7614050236_9.get()
                                                _stmt_stack[-1].append(value_210)
                                                if value_210 is None:
                                                    raise PortableFault(1, None)
                                                value_211 = value_210.get()
                                                _stmt_stack[-1].append(value_211)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_212 = local_t2p_l144_afba9a0f90_49.get()
                                                        value_213 = local_t2p_l146_e0c98ecf34_54.get()
                                                        value_214 = unit_f0520b472821.Type_t2p_rt_browser_document_owner_ts_ResizeD_23fe8ff630(value_212, value_213)
                                                        local_t2p_l156_cfe87aebb9_214 = _roots.bind(_Cell(value_214))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_216 = _roots.keep(local_t2p_l156_cfe87aebb9_214)
                                                    value_217 = value_216
                                                value_218 = value_211.capacity
                                                try:
                                                    value_211.cells.append(_Cell(value_217))
                                                    value_219 = len(value_211.cells)
                                                    value_211.capacity = value_218 if value_219 <= value_218 else max(value_219, max(1, value_218 * 2))
                                                    if value_211.capacity != value_218:
                                                        value_211.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_209()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_220 = local_t2p_l143_6d81c35155_30
                                value_221 = value_220 + 1.0
                                local_t2p_l143_6d81c35155_30 = value_221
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
                try:
                    local_t2p_l157_50fb04dc1b_221 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_223 = local_t2p_l157_50fb04dc1b_221
                            value_224 = local_t2p_l142_7614050236_9.get()
                            if value_224 is None:
                                raise PortableFault(1, None)
                            value_225 = value_224.get()
                            value_226 = len(value_225.cells)
                            value_227 = int(value_226) & ((1 << 64) - 1)
                            value_228 = float(value_227)
                            value_229 = value_223 < value_228
                            value_230 = value_229
                            if value_229:
                                value_231 = local_t2p_l139_5521bc3a57_0.get()
                                if value_231 is None:
                                    raise PortableFault(1, None)
                                value_232 = value_231.get()
                                value_233 = (value_232._fields[13].get() if value_232._addressed & (1 << 13) else value_232._fields[13])
                                if value_233 is None:
                                    raise PortableFault(1, None)
                                value_234 = value_233.get()
                                value_235 = (value_234._fields[7].get() if value_234._addressed & (1 << 7) else value_234._fields[7])
                                value_236 = not (value_235)
                                value_230 = value_236
                            value_237 = value_230
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_237:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_238 = local_t2p_l142_7614050236_9.get()
                                    if value_238 is None:
                                        raise PortableFault(1, None)
                                    value_239 = value_238.get()
                                    value_240 = local_t2p_l157_50fb04dc1b_221
                                    value_241 = value_240
                                    if math.isnan(value_241):
                                        value_241 = 0
                                    elif math.isinf(value_241):
                                        value_241 = ((1 << 64) - 1) if value_241 > 0 else 0
                                    else:
                                        value_241 = int(value_241)
                                    value_242 = int(value_241) & ((1 << 64) - 1)
                                    if value_242 < 0 or value_242 >= len(value_239.cells):
                                        raise PortableFault(1, None)
                                    value_243 = value_239.cells[value_242].get()
                                    local_t2p_l158_d72a5b5a82_243 = _roots.bind(_Cell(value_243))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_245 = local_t2p_l158_d72a5b5a82_243.get()
                                    if value_245 is None:
                                        raise PortableFault(1, None)
                                    value_246 = value_245.get()
                                    value_247 = (value_246._fields[0].get() if value_246._addressed & (1 << 0) else value_246._fields[0])
                                    local_t2p_l159_6525af1b89_247 = _roots.bind(_Cell(value_247))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_249 = None
                                    try:
                                        try:
                                            def value_251():
                                                nonlocal local_t2p_l157_50fb04dc1b_221
                                                with _roots.heap.statement_context:
                                                    value_252 = local_t2p_l139_5521bc3a57_0.get()
                                                    _stmt_stack[-1].append(value_252)
                                                    if value_252 is None:
                                                        raise PortableFault(1, None)
                                                    value_253 = value_252.get()
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = (value_253._fields[3].get() if value_253._addressed & (1 << 3) else value_253._fields[3])
                                                    _stmt_stack[-1].append(value_254)
                                                    if value_254 is None:
                                                        raise PortableFault(1, None)
                                                    value_255 = value_254.get()
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = (value_255._fields[6].get() if value_255._addressed & (1 << 6) else value_255._fields[6])
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = local_t2p_l158_d72a5b5a82_243.get()
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = _Cell(value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = local_t2p_l159_6525af1b89_247.get()
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = _Cell(value_259)
                                                    _stmt_stack[-1].append(value_260)
                                                    def value_261(capture0, capture1):
                                                        def invoke():
                                                            return unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e(state, capture0, capture1)
                                                        def clone():
                                                            value_262 = capture0.get()
                                                            value_263 = _Cell(value_262)
                                                            value_264 = capture1.get()
                                                            value_265 = _Cell(value_264)
                                                            return value_261(value_263, value_265)
                                                        return _Function(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e, invoke, clone, state._function_code(unit_2df50d0e8abb.fn_t2p_rt_browser_document_owner_ts_t2p_sta_e3d434893e), (state, capture0, capture1,))
                                                    value_266 = _roots.keep(value_261(value_258, value_260))
                                                    if value_256 is None:
                                                        raise PortableFault(1, None)
                                                    value_267 = value_256.invoke(value_266)
                                                    _stmt_stack[-1].append(value_267)
                                            value_251()
                                        except _Thrown as value_250:
                                            if value_250.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l160_dba3228c45_267 = _roots.bind(_Cell(value_250.value))
                                                    with _roots.heap.statement_context:
                                                        value_269 = local_t2p_l139_5521bc3a57_0.get()
                                                        _stmt_stack[-1].append(value_269)
                                                        if value_269 is None:
                                                            raise PortableFault(1, None)
                                                        value_270 = value_269.get()
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = (value_270._fields[3].get() if value_270._addressed & (1 << 3) else value_270._fields[3])
                                                        _stmt_stack[-1].append(value_271)
                                                        if value_271 is None:
                                                            raise PortableFault(1, None)
                                                        value_272 = value_271.get()
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = (value_272._fields[5].get() if value_272._addressed & (1 << 5) else value_272._fields[5])
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = local_t2p_l160_dba3228c45_267.get()
                                                        _stmt_stack[-1].append(value_274)
                                                        if value_273 is None:
                                                            raise PortableFault(1, None)
                                                        value_275 = value_273.invoke(value_274)
                                            else:
                                                raise
                                    except BaseException as value_250:
                                        value_249 = value_250
                                    if not isinstance(value_249, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_249):
                                                pass
                                        except BaseException as value_250:
                                            value_249 = value_250
                                    if value_249 is not None:
                                        raise value_249
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_276 = local_t2p_l157_50fb04dc1b_221
                                value_277 = value_276 + 1.0
                                local_t2p_l157_50fb04dc1b_221 = value_277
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

_linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f = False
def fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f(state, local_t2p_l448_5962b1b3fa_0, local_t2p_l449_a4336b834a_1, local_t2p_l450_ac16e4845a_2, local_t2p_l451_be64301109_3, local_t2p_l452_bb5b1c697e_4, local_t2p_l453_89415d9cf4_5):
    "Generated function: fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f"
    global _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f, unit_7b3fe7ddb961
    if not _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        _linked_fn_t2p_rt_browser_document_owner_ts_t2p_sta_130997960f = True
    with state._heap.frame(state, (local_t2p_l448_5962b1b3fa_0, local_t2p_l449_a4336b834a_1, local_t2p_l450_ac16e4845a_2, local_t2p_l451_be64301109_3, local_t2p_l452_bb5b1c697e_4, local_t2p_l453_89415d9cf4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l449_a4336b834a_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l448_5962b1b3fa_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l452_bb5b1c697e_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l450_ac16e4845a_2.get()
                if value_8 is None:
                    raise PortableFault(1, None)
                value_11 = value_8.invoke(value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l451_be64301109_3.get()
                if value_7 is None:
                    raise PortableFault(1, None)
                value_13 = value_7.invoke(value_11, value_12)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsNumber_15790____b522d4f33e(state, value_14)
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
            return None
        except _Return as returned:
            return returned.value
