# Generated Python functions and control flow; no executable IR payload.
from pcc_web.runtime import _css_access
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_dom_ts_JsBrowserDom_1288__e00cf1a28a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663634366636643566373437335f7334613733343237323666373737333635373234343666366435663331333233383338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_state_4ba69735ca(self):
        return self._cell(0)

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(1)

    @property
    def _slot_prototypes_d27b16f8b5(self):
        return self._cell(2)

    @property
    def _slot_constructors_ea19bbb04b(self):
        return self._cell(3)

    @property
    def _slot_wrappers_d42192f34f(self):
        return self._cell(4)

    @property
    def _slot_errors_be4bd56772(self):
        return self._cell(5)

    @property
    def _slot_view_2bcb43cbc8(self):
        return self._cell(6)

class Type_t2p_rt_browser_dom_ts_JsBrowserDomError__1073b85689(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363237323666373737333635373235663634366636643566373437335f733461373334323732366637373733363537323434366636643435373237323666373235663331333533313334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(3)

_linked_fn_t2p_rt_browser_dom_ts_object_1690____e39642591a = False
def fn_t2p_rt_browser_dom_ts_object_1690____e39642591a(state, local_t2p_l3981_f7533ad76f_0):
    "Generated function: fn_t2p_rt_browser_dom_ts_object_1690____e39642591a"
    global _linked_fn_t2p_rt_browser_dom_ts_object_1690____e39642591a, unit_73e301235121, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_browser_dom_ts_object_1690____e39642591a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_browser_dom_ts_object_1690____e39642591a = True
    with state._heap.frame(state, (local_t2p_l3981_f7533ad76f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l3981_f7533ad76f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._read_tag_37f69ecb266d05(value_2, _roots.operands[-1])
                value_4 = value_3 == 6
                if value_4:
                    try:
                        value_5 = local_t2p_l3981_f7533ad76f_0.get()
                        if value_5.tag != 6:
                            raise PortableFault(1, None)
                        value_6 = value_5._read(0)
                        _roots.operands[0].append(value_6)
                        return value_6
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_7 = _Cell("t2p: DOM object storage missing")
                _roots.operands[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_7)
                _roots.operands[-1].append(value_8)
            try:
                value_9 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[0].append(value_9)
                return value_9
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, local_t2p_l3982_61b35f3fc7_0, local_t2p_l3983_71d9c1128d_1, local_t2p_l3984_40f0d3ff2a_2):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4"
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4 = True
    with state._heap.frame(state, (local_t2p_l3982_61b35f3fc7_0, local_t2p_l3983_71d9c1128d_1, local_t2p_l3984_40f0d3ff2a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3985_939d089c10_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l3985_939d089c10_3
                            value_6 = local_t2p_l3982_61b35f3fc7_0.get()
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
                            value_13 = value_5 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l3982_61b35f3fc7_0.get()
                                _roots.operands[-1].append(value_15)
                                if value_15 is None:
                                    raise PortableFault(1, None)
                                value_16 = value_15.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = local_t2p_l3985_939d089c10_3
                                value_20 = _roots.keep(value_19)
                                if math.isnan(value_20):
                                    value_20 = 0
                                elif math.isinf(value_20):
                                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                else:
                                    value_20 = int(value_20)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                if value_21 < 0 or value_21 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_22 = value_18.cells[value_21].get()
                                value_23 = local_t2p_l3983_71d9c1128d_1.get()
                                value_24 = value_22 == value_23
                                if value_24:
                                    with _roots.heap.statement_context:
                                        value_25 = local_t2p_l3984_40f0d3ff2a_2.get()
                                        if value_25:
                                            value_27 = local_t2p_l3982_61b35f3fc7_0.get()
                                            _roots.operands[-1].append(value_27)
                                            if value_27 is None:
                                                raise PortableFault(1, None)
                                            value_28 = value_27.get()
                                            _roots.operands[-1].append(value_28)
                                            value_29 = (value_28._fields[2].get() if value_28._addressed & (1 << 2) else value_28._fields[2])
                                            _roots.operands[-1].append(value_29)
                                            if value_29 is None:
                                                raise PortableFault(1, None)
                                            value_30 = value_29.get()
                                            _roots.operands[-1].append(value_30)
                                            value_31 = local_t2p_l3985_939d089c10_3
                                            value_32 = _roots.keep(value_31)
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
                                            _roots.operands[-1].append(value_34)
                                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                            _roots.operands[-1].append(value_35)
                                            value_26 = value_35
                                        else:
                                            value_36 = local_t2p_l3982_61b35f3fc7_0.get()
                                            _roots.operands[-1].append(value_36)
                                            if value_36 is None:
                                                raise PortableFault(1, None)
                                            value_37 = value_36.get()
                                            _roots.operands[-1].append(value_37)
                                            value_38 = (value_37._fields[3].get() if value_37._addressed & (1 << 3) else value_37._fields[3])
                                            _roots.operands[-1].append(value_38)
                                            if value_38 is None:
                                                raise PortableFault(1, None)
                                            value_39 = value_38.get()
                                            _roots.operands[-1].append(value_39)
                                            value_40 = local_t2p_l3985_939d089c10_3
                                            value_41 = _roots.keep(value_40)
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
                                            _roots.operands[-1].append(value_43)
                                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                            _roots.operands[-1].append(value_44)
                                            value_26 = value_44
                                        _roots.operands[0].append(value_26)
                                        return value_26
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_45 = local_t2p_l3985_939d089c10_3
                                value_46 = value_45 + 1.0
                                local_t2p_l3985_939d089c10_3 = value_46
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_47 = local_t2p_l3983_71d9c1128d_1.get()
                value_48 = "t2p: original DOM class is not in the captured profile: " + value_47
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_49)
                _roots.operands[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96 = False
def fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96(state, local_t2p_l3986_4c2f0f7598_0, local_t2p_l3987_2b3ccfb867_1):
    "Generated function: fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96"
    global _linked_fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_c2ac3f5fb2c9
    if not _linked_fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        _linked_fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96 = True
    with state._heap.frame(state, (local_t2p_l3986_4c2f0f7598_0, local_t2p_l3987_2b3ccfb867_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l3987_2b3ccfb867_1.get()
                value_4 = value_3 == "Object.prototype"
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_6)
                        _roots.operands[-1].append(value_7)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l3987_2b3ccfb867_1.get()
                value_9 = value_8 == "Function.prototype"
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = state.global_t2p_rt_core_ts_functionPrototype_55121___71f5feb24f.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_11)
                        _roots.operands[-1].append(value_12)
                        _roots.operands[0].append(value_12)
                        return value_12
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l3987_2b3ccfb867_1.get()
                value_14 = value_13 == "null"
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_15)
                        _roots.operands[0].append(value_15)
                        return value_15
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3988_cbc3aed77e_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l3988_cbc3aed77e_15
                            value_18 = local_t2p_l3986_4c2f0f7598_0.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_17 < value_24
                            value_26 = value_25
                        finally:
                            _roots.heap.poll()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l3987_2b3ccfb867_1.get()
                                value_28 = local_t2p_l3986_4c2f0f7598_0.get()
                                _roots.operands[-1].append(value_28)
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                _roots.operands[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = local_t2p_l3988_cbc3aed77e_15
                                value_33 = _roots.keep(value_32)
                                if math.isnan(value_33):
                                    value_33 = 0
                                elif math.isinf(value_33):
                                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                                else:
                                    value_33 = int(value_33)
                                value_34 = int(value_33) & ((1 << 64) - 1)
                                if value_34 < 0 or value_34 >= len(value_31.cells):
                                    raise PortableFault(1, None)
                                value_35 = value_31.cells[value_34].get()
                                value_36 = value_35 + ".prototype"
                                value_37 = value_27 == value_36
                                if value_37:
                                    try:
                                        value_38 = local_t2p_l3986_4c2f0f7598_0.get()
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                                        if value_40 is None:
                                            raise PortableFault(1, None)
                                        value_41 = value_40.get()
                                        value_42 = local_t2p_l3988_cbc3aed77e_15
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
                                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                        _roots.operands[0].append(value_46)
                                        return value_46
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_47 = local_t2p_l3987_2b3ccfb867_1.get()
                                value_48 = local_t2p_l3986_4c2f0f7598_0.get()
                                _roots.operands[-1].append(value_48)
                                if value_48 is None:
                                    raise PortableFault(1, None)
                                value_49 = value_48.get()
                                _roots.operands[-1].append(value_49)
                                value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                                _roots.operands[-1].append(value_50)
                                if value_50 is None:
                                    raise PortableFault(1, None)
                                value_51 = value_50.get()
                                _roots.operands[-1].append(value_51)
                                value_52 = local_t2p_l3988_cbc3aed77e_15
                                value_53 = _roots.keep(value_52)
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
                                value_56 = value_55 + ".constructor"
                                value_57 = value_47 == value_56
                                if value_57:
                                    try:
                                        value_58 = local_t2p_l3986_4c2f0f7598_0.get()
                                        if value_58 is None:
                                            raise PortableFault(1, None)
                                        value_59 = value_58.get()
                                        value_60 = (value_59._fields[3].get() if value_59._addressed & (1 << 3) else value_59._fields[3])
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        value_62 = local_t2p_l3988_cbc3aed77e_15
                                        value_63 = value_62
                                        if math.isnan(value_63):
                                            value_63 = 0
                                        elif math.isinf(value_63):
                                            value_63 = ((1 << 64) - 1) if value_63 > 0 else 0
                                        else:
                                            value_63 = int(value_63)
                                        value_64 = int(value_63) & ((1 << 64) - 1)
                                        if value_64 < 0 or value_64 >= len(value_61.cells):
                                            raise PortableFault(1, None)
                                        value_65 = value_61.cells[value_64].get()
                                        value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                                        _roots.operands[0].append(value_66)
                                        return value_66
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_67 = local_t2p_l3988_cbc3aed77e_15
                                value_68 = value_67 + 1.0
                                local_t2p_l3988_cbc3aed77e_15 = value_68
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_69 = local_t2p_l3987_2b3ccfb867_1.get()
                value_70 = value_69 == "Error.prototype"
                if value_70:
                    with _roots.heap.statement_context:
                        value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsErrorClass_84824____3781843aa4(state)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell("prototype")
                        _roots.operands[-1].append(value_73)
                        value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_72, value_73)
                        _roots.operands[-1].append(value_74)
                        _roots.operands[0].append(value_74)
                        return value_74
                else:
                    pass
            with _roots.heap.statement_context:
                value_75 = local_t2p_l3987_2b3ccfb867_1.get()
                value_76 = "t2p: original DOM parent is not bound: " + value_75
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_77)
                _roots.operands[-1].append(value_78)
                _roots.operands[0].append(value_78)
                return value_78
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, local_t2p_l3989_04040d5027_0, local_t2p_l3990_3d98eaecdf_1, local_t2p_l3991_efba53eae9_2) -> float:
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0"
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0, unit_232313f05355, unit_73e301235121, unit_ac2a4879f67a, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _bound_result = _css_access.receiver_index(local_t2p_l3989_04040d5027_0, local_t2p_l3990_3d98eaecdf_1, local_t2p_l3991_efba53eae9_2)
            if _bound_result is not None:
                state._heap.poll((state, local_t2p_l3989_04040d5027_0, local_t2p_l3990_3d98eaecdf_1, local_t2p_l3991_efba53eae9_2, _bound_result))
                return _bound_result
    with state._heap.frame(state, (local_t2p_l3989_04040d5027_0, local_t2p_l3990_3d98eaecdf_1, local_t2p_l3991_efba53eae9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l3992_857a8a6be4_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l3992_857a8a6be4_3
                            value_6 = local_t2p_l3989_04040d5027_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[4].get() if value_7._addressed & (1 << 4) else value_7._fields[4])
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.get()
                            value_10 = len(value_9.cells)
                            value_11 = int(value_10) & ((1 << 64) - 1)
                            value_12 = float(value_11)
                            value_13 = value_5 < value_12
                            value_14 = value_13
                        finally:
                            _roots.heap.poll()
                        if not value_14:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_15 = local_t2p_l3989_04040d5027_0.get()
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
                                value_19 = local_t2p_l3992_857a8a6be4_3
                                value_20 = _roots.keep(value_19)
                                if math.isnan(value_20):
                                    value_20 = 0
                                elif math.isinf(value_20):
                                    value_20 = ((1 << 64) - 1) if value_20 > 0 else 0
                                else:
                                    value_20 = int(value_20)
                                value_21 = int(value_20) & ((1 << 64) - 1)
                                if value_21 < 0 or value_21 >= len(value_18.cells):
                                    raise PortableFault(1, None)
                                value_22 = value_18.cells[value_21].get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _storage._read_tag_37f69ecb266d05(value_22, _roots.operands[-1])
                                value_24 = value_23 == 6
                                value_25 = value_24
                                if value_24:
                                    value_26 = local_t2p_l3989_04040d5027_0.get()
                                    _roots.operands[-1].append(value_26)
                                    if value_26 is None:
                                        raise PortableFault(1, None)
                                    value_27 = value_26.get()
                                    _roots.operands[-1].append(value_27)
                                    value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                    _roots.operands[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _roots.operands[-1].append(value_29)
                                    value_30 = local_t2p_l3992_857a8a6be4_3
                                    value_31 = _roots.keep(value_30)
                                    if math.isnan(value_31):
                                        value_31 = 0
                                    elif math.isinf(value_31):
                                        value_31 = ((1 << 64) - 1) if value_31 > 0 else 0
                                    else:
                                        value_31 = int(value_31)
                                    value_32 = int(value_31) & ((1 << 64) - 1)
                                    if value_32 < 0 or value_32 >= len(value_29.cells):
                                        raise PortableFault(1, None)
                                    value_33 = value_29.cells[value_32].get()
                                    _roots.operands[-1].append(value_33)
                                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                    _roots.operands[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = local_t2p_l3990_3d98eaecdf_1.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_35, value_38)
                                    value_25 = value_39
                                if value_25:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l3989_04040d5027_0.get()
                                            _roots.operands[-1].append(value_40)
                                            if value_40 is None:
                                                raise PortableFault(1, None)
                                            value_41 = value_40.get()
                                            _roots.operands[-1].append(value_41)
                                            value_42 = (value_41._fields[0].get() if value_41._addressed & (1 << 0) else value_41._fields[0])
                                            _roots.operands[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _roots.operands[-1].append(value_43)
                                            value_44 = local_t2p_l3992_857a8a6be4_3
                                            value_45 = _Cell(value_44)
                                            _roots.operands[-1].append(value_45)
                                            value_46 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_43, value_45)
                                            _roots.operands[-1].append(value_46)
                                            local_t2p_l3993_6f50e87a91_46 = _roots.bind(_Cell(value_46))
                                        with _roots.heap.statement_context:
                                            value_48 = local_t2p_l3991_efba53eae9_2.get()
                                            value_49 = value_48 == "Node"
                                            value_50 = value_49
                                            if not value_49:
                                                value_51 = local_t2p_l3991_efba53eae9_2.get()
                                                value_52 = value_51 == "Document"
                                                value_53 = value_52
                                                if value_52:
                                                    value_54 = local_t2p_l3992_857a8a6be4_3
                                                    value_55 = value_54 == 0.0
                                                    value_53 = value_55
                                                value_50 = value_53
                                            value_56 = value_50
                                            if not value_50:
                                                value_57 = local_t2p_l3991_efba53eae9_2.get()
                                                value_58 = value_57 == "Element"
                                                value_59 = value_58
                                                if value_58:
                                                    value_60 = local_t2p_l3993_6f50e87a91_46.get()
                                                    _roots.operands[-1].append(value_60)
                                                    if value_60 is None:
                                                        raise PortableFault(1, None)
                                                    value_61 = value_60.get()
                                                    _roots.operands[-1].append(value_61)
                                                    value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                                                    value_63 = value_62 != ""
                                                    value_59 = value_63
                                                value_56 = value_59
                                            value_64 = value_56
                                            if not value_56:
                                                value_65 = local_t2p_l3991_efba53eae9_2.get()
                                                value_66 = value_65 == "CharacterData"
                                                value_67 = value_66
                                                if value_66:
                                                    value_68 = local_t2p_l3993_6f50e87a91_46.get()
                                                    _roots.operands[-1].append(value_68)
                                                    if value_68 is None:
                                                        raise PortableFault(1, None)
                                                    value_69 = value_68.get()
                                                    _roots.operands[-1].append(value_69)
                                                    value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                                                    value_71 = value_70 == "#text"
                                                    value_72 = value_71
                                                    if not value_71:
                                                        value_73 = local_t2p_l3993_6f50e87a91_46.get()
                                                        _roots.operands[-1].append(value_73)
                                                        if value_73 is None:
                                                            raise PortableFault(1, None)
                                                        value_74 = value_73.get()
                                                        _roots.operands[-1].append(value_74)
                                                        value_75 = (value_74._fields[1].get() if value_74._addressed & (1 << 1) else value_74._fields[1])
                                                        value_76 = value_75 == "#comment"
                                                        value_72 = value_76
                                                    value_67 = value_72
                                                value_64 = value_67
                                            if value_64:
                                                def value_77():
                                                    nonlocal local_t2p_l3992_857a8a6be4_3
                                                    with _roots.heap.statement_context:
                                                        value_78 = local_t2p_l3992_857a8a6be4_3
                                                        raise _Return(value_78)
                                                value_77()
                                            else:
                                                pass
                                        with _roots.heap.statement_context:
                                            value_79 = _Cell("Illegal invocation")
                                            _roots.operands[-1].append(value_79)
                                            value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_79)
                                            _roots.operands[-1].append(value_80)
                                        try:
                                            value_81 = -(1.0)
                                            return value_81
                                        finally:
                                            _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_82 = local_t2p_l3992_857a8a6be4_3
                                value_83 = value_82 + 1.0
                                local_t2p_l3992_857a8a6be4_3 = value_83
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_84 = local_t2p_l3990_3d98eaecdf_1.get()
                _roots.operands[-1].append(value_84)
                value_85 = _storage._read_tag_37f69ecb266d05(value_84, _roots.operands[-1])
                value_86 = value_85 == 6
                value_87 = value_86
                if value_86:
                    value_88 = local_t2p_l3990_3d98eaecdf_1.get()
                    _roots.operands[-1].append(value_88)
                    if value_88.tag != 6:
                        raise PortableFault(1, None)
                    value_89 = value_88._read(0)
                    _roots.operands[-1].append(value_89)
                    if value_89 is None:
                        raise PortableFault(1, None)
                    value_90 = value_89.get()
                    _roots.operands[-1].append(value_90)
                    value_91 = (value_90._fields[5].get() if value_90._addressed & (1 << 5) else value_90._fields[5])
                    _roots.operands[-1].append(value_91)
                    value_92 = _storage._copy_798546d244897c(value_91, False)
                    _roots.operands[-1].append(value_92)
                    value_93 = value_92.tag
                    value_94 = value_93 == 35
                    value_87 = value_94
                if value_87:
                    with _roots.heap.statement_context:
                        value_95 = _Cell("t2p: cross-document DOM receiver needs its original realm/adoption protocol")
                        _roots.operands[-1].append(value_95)
                        value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_95)
                        _roots.operands[-1].append(value_96)
                else:
                    pass
            with _roots.heap.statement_context:
                value_97 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_97)
                value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_97)
                _roots.operands[-1].append(value_98)
            try:
                value_99 = -(1.0)
                return value_99
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_getter_3373____9f3303c2fd = False
def fn_t2p_rt_browser_dom_ts_getter_3373____9f3303c2fd(state, local_t2p_l3994_9c532acf9c_0, local_t2p_l3995_07528b0b93_1, local_t2p_l3996_fa46208a0f_2, local_t2p_l3997_04cf8d28bd_3):
    "Generated function: fn_t2p_rt_browser_dom_ts_getter_3373____9f3303c2fd"
    global _linked_fn_t2p_rt_browser_dom_ts_getter_3373____9f3303c2fd, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_e4b3e2c7752e, unit_eb89fb697373, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_dom_ts_getter_3373____9f3303c2fd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_namespace_379bd08760 as unit_e4b3e2c7752e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_dom_ts_getter_3373____9f3303c2fd = True
    with state._heap.frame(state, (local_t2p_l3994_9c532acf9c_0, local_t2p_l3995_07528b0b93_1, local_t2p_l3996_fa46208a0f_2, local_t2p_l3997_04cf8d28bd_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l3996_fa46208a0f_2.get()
                value_6 = value_5 == "DOMException"
                if value_6:
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l3998_9b8deb3704_6 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_8 = local_t2p_l3998_9b8deb3704_6
                                    value_9 = local_t2p_l3994_9c532acf9c_0.get()
                                    if value_9 is None:
                                        raise PortableFault(1, None)
                                    value_10 = value_9.get()
                                    value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    value_13 = len(value_12.cells)
                                    value_14 = int(value_13) & ((1 << 64) - 1)
                                    value_15 = float(value_14)
                                    value_16 = value_8 < value_15
                                    value_17 = value_16
                                finally:
                                    _roots.heap.poll()
                                if not value_17:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l3995_07528b0b93_1.get()
                                        _roots.operands[-1].append(value_18)
                                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                        _roots.operands[-1].append(value_19)
                                        value_20 = _Cell(value_19)
                                        _roots.operands[-1].append(value_20)
                                        value_21 = local_t2p_l3994_9c532acf9c_0.get()
                                        _roots.operands[-1].append(value_21)
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        _roots.operands[-1].append(value_22)
                                        value_23 = (value_22._fields[5].get() if value_22._addressed & (1 << 5) else value_22._fields[5])
                                        _roots.operands[-1].append(value_23)
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        _roots.operands[-1].append(value_24)
                                        value_25 = local_t2p_l3998_9b8deb3704_6
                                        value_26 = _roots.keep(value_25)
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
                                        _roots.operands[-1].append(value_28)
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        _roots.operands[-1].append(value_29)
                                        value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                        _roots.operands[-1].append(value_30)
                                        value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                        _roots.operands[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _roots.operands[-1].append(value_32)
                                        value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_20, value_32)
                                        if value_33:
                                            def value_34():
                                                nonlocal local_t2p_l3998_9b8deb3704_6
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_35 = local_t2p_l3994_9c532acf9c_0.get()
                                                        if value_35 is None:
                                                            raise PortableFault(1, None)
                                                        value_36 = value_35.get()
                                                        value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                                                        if value_37 is None:
                                                            raise PortableFault(1, None)
                                                        value_38 = value_37.get()
                                                        value_39 = local_t2p_l3998_9b8deb3704_6
                                                        value_40 = value_39
                                                        if math.isnan(value_40):
                                                            value_40 = 0
                                                        elif math.isinf(value_40):
                                                            value_40 = ((1 << 64) - 1) if value_40 > 0 else 0
                                                        else:
                                                            value_40 = int(value_40)
                                                        value_41 = int(value_40) & ((1 << 64) - 1)
                                                        if value_41 < 0 or value_41 >= len(value_38.cells):
                                                            raise PortableFault(1, None)
                                                        value_42 = value_38.cells[value_41].get()
                                                        local_t2p_l3999_ec311db76f_42 = _roots.bind(_Cell(value_42))
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        value_44 = local_t2p_l3997_04cf8d28bd_3.get()
                                                        value_45 = value_44 == "code"
                                                        if value_45:
                                                            value_47 = local_t2p_l3999_ec311db76f_42.get()
                                                            _roots.operands[-1].append(value_47)
                                                            if value_47 is None:
                                                                raise PortableFault(1, None)
                                                            value_48 = value_47.get()
                                                            _roots.operands[-1].append(value_48)
                                                            value_49 = (value_48._fields[3].get() if value_48._addressed & (1 << 3) else value_48._fields[3])
                                                            value_50 = _Cell(value_49)
                                                            _roots.operands[-1].append(value_50)
                                                            value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_50)
                                                            _roots.operands[-1].append(value_51)
                                                            value_46 = value_51
                                                        else:
                                                            value_52 = local_t2p_l3997_04cf8d28bd_3.get()
                                                            value_53 = value_52 == "name"
                                                            if value_53:
                                                                value_55 = local_t2p_l3999_ec311db76f_42.get()
                                                                _roots.operands[-1].append(value_55)
                                                                if value_55 is None:
                                                                    raise PortableFault(1, None)
                                                                value_56 = value_55.get()
                                                                _roots.operands[-1].append(value_56)
                                                                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                                                                value_54 = value_57
                                                            else:
                                                                value_58 = local_t2p_l3999_ec311db76f_42.get()
                                                                _roots.operands[-1].append(value_58)
                                                                if value_58 is None:
                                                                    raise PortableFault(1, None)
                                                                value_59 = value_58.get()
                                                                _roots.operands[-1].append(value_59)
                                                                value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                                                                value_54 = value_60
                                                            value_61 = _Cell(value_54)
                                                            _roots.operands[-1].append(value_61)
                                                            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_61)
                                                            _roots.operands[-1].append(value_62)
                                                            value_46 = value_62
                                                        raise _Return(value_46)
                                            value_34()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_63 = local_t2p_l3998_9b8deb3704_6
                                        value_64 = value_63 + 1.0
                                        local_t2p_l3998_9b8deb3704_6 = value_64
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    with _roots.heap.statement_context:
                        value_65 = _Cell("Illegal invocation")
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_65)
                        _roots.operands[-1].append(value_66)
                        _roots.operands[0].append(value_66)
                        return value_66
                else:
                    pass
            with _roots.heap.statement_context:
                value_67 = local_t2p_l3994_9c532acf9c_0.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l3995_07528b0b93_1.get()
                _roots.operands[-1].append(value_69)
                value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l3996_fa46208a0f_2.get()
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_68, value_71, value_73)
                local_t2p_l4000_3044614cec_74 = value_74
            with _roots.heap.statement_context:
                value_76 = local_t2p_l3994_9c532acf9c_0.get()
                _roots.operands[-1].append(value_76)
                if value_76 is None:
                    raise PortableFault(1, None)
                value_77 = value_76.get()
                _roots.operands[-1].append(value_77)
                value_78 = (value_77._fields[0].get() if value_77._addressed & (1 << 0) else value_77._fields[0])
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l4000_3044614cec_74
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_79, value_81)
                _roots.operands[-1].append(value_82)
                local_t2p_l4001_1b599e42f1_82 = _roots.bind(_Cell(value_82))
            with _roots.heap.statement_context:
                value_84 = local_t2p_l3996_fa46208a0f_2.get()
                value_85 = value_84 == "Document"
                if value_85:
                    with _roots.heap.statement_context:
                        value_86 = local_t2p_l3994_9c532acf9c_0.get()
                        _roots.operands[-1].append(value_86)
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = (value_87._fields[0].get() if value_87._addressed & (1 << 0) else value_87._fields[0])
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(0.0)
                        _roots.operands[-1].append(value_90)
                        value_91 = _Cell("html")
                        _roots.operands[-1].append(value_91)
                        value_92 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_89, value_90, value_91)
                        local_t2p_l4002_990dbf0348_92 = value_92
                    with _roots.heap.statement_context:
                        value_94 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_95 = value_94 == "documentElement"
                        if value_95:
                            with _roots.heap.statement_context:
                                value_96 = local_t2p_l3994_9c532acf9c_0.get()
                                _roots.operands[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _roots.operands[-1].append(value_97)
                                value_98 = local_t2p_l4002_990dbf0348_92
                                value_99 = _Cell(value_98)
                                _roots.operands[-1].append(value_99)
                                value_100 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_97, value_99)
                                _roots.operands[-1].append(value_100)
                                _roots.operands[0].append(value_100)
                                return value_100
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_101 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_102 = value_101 == "head"
                        value_103 = value_102
                        if not value_102:
                            value_104 = local_t2p_l3997_04cf8d28bd_3.get()
                            value_105 = value_104 == "body"
                            value_103 = value_105
                        if value_103:
                            with _roots.heap.statement_context:
                                value_106 = local_t2p_l3994_9c532acf9c_0.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _roots.operands[-1].append(value_107)
                                value_108 = local_t2p_l4002_990dbf0348_92
                                value_109 = value_108 < 0.0
                                if value_109:
                                    value_111 = _roots.keep(-(1.0))
                                    value_110 = value_111
                                else:
                                    value_112 = local_t2p_l3994_9c532acf9c_0.get()
                                    _roots.operands[-1].append(value_112)
                                    if value_112 is None:
                                        raise PortableFault(1, None)
                                    value_113 = value_112.get()
                                    _roots.operands[-1].append(value_113)
                                    value_114 = (value_113._fields[0].get() if value_113._addressed & (1 << 0) else value_113._fields[0])
                                    _roots.operands[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _roots.operands[-1].append(value_115)
                                    value_116 = local_t2p_l4002_990dbf0348_92
                                    value_117 = _Cell(value_116)
                                    _roots.operands[-1].append(value_117)
                                    value_118 = local_t2p_l3997_04cf8d28bd_3.get()
                                    value_119 = _Cell(value_118)
                                    _roots.operands[-1].append(value_119)
                                    value_120 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomFindElement__a8c14193b1(state, value_115, value_117, value_119)
                                    value_110 = value_120
                                value_121 = _Cell(value_110)
                                _roots.operands[-1].append(value_121)
                                value_122 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_107, value_121)
                                _roots.operands[-1].append(value_122)
                                _roots.operands[0].append(value_122)
                                return value_122
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_123 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_124 = value_123 == "defaultView"
                        if value_124:
                            try:
                                value_125 = local_t2p_l3994_9c532acf9c_0.get()
                                if value_125 is None:
                                    raise PortableFault(1, None)
                                value_126 = value_125.get()
                                value_127 = (value_126._fields[6].get() if value_126._addressed & (1 << 6) else value_126._fields[6])
                                value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                _roots.operands[0].append(value_128)
                                return value_128
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_129 = local_t2p_l3996_fa46208a0f_2.get()
                value_130 = value_129 == "Node"
                value_131 = value_130
                if value_130:
                    value_132 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_133 = value_132 == "nodeType"
                    value_131 = value_133
                if value_131:
                    with _roots.heap.statement_context:
                        value_134 = local_t2p_l4001_1b599e42f1_82.get()
                        _roots.operands[-1].append(value_134)
                        if value_134 is None:
                            raise PortableFault(1, None)
                        value_135 = value_134.get()
                        _roots.operands[-1].append(value_135)
                        value_136 = (value_135._fields[2].get() if value_135._addressed & (1 << 2) else value_135._fields[2])
                        value_137 = value_136 != ""
                        if value_137:
                            value_138 = 1.0
                        else:
                            value_139 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_139)
                            if value_139 is None:
                                raise PortableFault(1, None)
                            value_140 = value_139.get()
                            _roots.operands[-1].append(value_140)
                            value_141 = (value_140._fields[1].get() if value_140._addressed & (1 << 1) else value_140._fields[1])
                            value_142 = value_141 == "#document"
                            if value_142:
                                value_143 = 9.0
                            else:
                                value_144 = local_t2p_l4001_1b599e42f1_82.get()
                                _roots.operands[-1].append(value_144)
                                if value_144 is None:
                                    raise PortableFault(1, None)
                                value_145 = value_144.get()
                                _roots.operands[-1].append(value_145)
                                value_146 = (value_145._fields[1].get() if value_145._addressed & (1 << 1) else value_145._fields[1])
                                value_147 = value_146 == "#documentType"
                                if value_147:
                                    value_148 = 10.0
                                else:
                                    value_149 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_149)
                                    if value_149 is None:
                                        raise PortableFault(1, None)
                                    value_150 = value_149.get()
                                    _roots.operands[-1].append(value_150)
                                    value_151 = (value_150._fields[1].get() if value_150._addressed & (1 << 1) else value_150._fields[1])
                                    value_152 = value_151 == "#text"
                                    if value_152:
                                        value_153 = 3.0
                                    else:
                                        value_154 = local_t2p_l4001_1b599e42f1_82.get()
                                        _roots.operands[-1].append(value_154)
                                        if value_154 is None:
                                            raise PortableFault(1, None)
                                        value_155 = value_154.get()
                                        _roots.operands[-1].append(value_155)
                                        value_156 = (value_155._fields[1].get() if value_155._addressed & (1 << 1) else value_155._fields[1])
                                        value_157 = value_156 == "#comment"
                                        if value_157:
                                            value_158 = 8.0
                                        else:
                                            value_158 = 11.0
                                        value_153 = value_158
                                    value_148 = value_153
                                value_143 = value_148
                            value_138 = value_143
                        value_159 = _Cell(value_138)
                        _roots.operands[-1].append(value_159)
                        value_160 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_159)
                        _roots.operands[-1].append(value_160)
                        _roots.operands[0].append(value_160)
                        return value_160
                else:
                    pass
            with _roots.heap.statement_context:
                value_161 = local_t2p_l3996_fa46208a0f_2.get()
                value_162 = value_161 == "Node"
                value_163 = value_162
                if value_162:
                    value_164 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_165 = value_164 == "textContent"
                    value_163 = value_165
                if value_163:
                    with _roots.heap.statement_context:
                        value_166 = local_t2p_l3994_9c532acf9c_0.get()
                        _roots.operands[-1].append(value_166)
                        if value_166 is None:
                            raise PortableFault(1, None)
                        value_167 = value_166.get()
                        _roots.operands[-1].append(value_167)
                        value_168 = (value_167._fields[0].get() if value_167._addressed & (1 << 0) else value_167._fields[0])
                        _roots.operands[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _roots.operands[-1].append(value_169)
                        value_170 = local_t2p_l4000_3044614cec_74
                        value_171 = _Cell(value_170)
                        _roots.operands[-1].append(value_171)
                        value_172 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomTextContent__4f11faf425(state, value_169, value_171)
                        _roots.operands[-1].append(value_172)
                        _roots.operands[0].append(value_172)
                        return value_172
                else:
                    pass
            with _roots.heap.statement_context:
                value_173 = local_t2p_l3996_fa46208a0f_2.get()
                value_174 = value_173 == "Node"
                value_175 = value_174
                if value_174:
                    value_176 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_177 = value_176 == "nodeValue"
                    value_175 = value_177
                if value_175:
                    with _roots.heap.statement_context:
                        value_178 = local_t2p_l4001_1b599e42f1_82.get()
                        _roots.operands[-1].append(value_178)
                        if value_178 is None:
                            raise PortableFault(1, None)
                        value_179 = value_178.get()
                        _roots.operands[-1].append(value_179)
                        value_180 = (value_179._fields[1].get() if value_179._addressed & (1 << 1) else value_179._fields[1])
                        value_181 = value_180 == "#text"
                        value_182 = value_181
                        if not value_181:
                            value_183 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_183)
                            if value_183 is None:
                                raise PortableFault(1, None)
                            value_184 = value_183.get()
                            _roots.operands[-1].append(value_184)
                            value_185 = (value_184._fields[1].get() if value_184._addressed & (1 << 1) else value_184._fields[1])
                            value_186 = value_185 == "#comment"
                            value_182 = value_186
                        if value_182:
                            value_188 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_188)
                            if value_188 is None:
                                raise PortableFault(1, None)
                            value_189 = value_188.get()
                            _roots.operands[-1].append(value_189)
                            value_190 = (value_189._fields[4].get() if value_189._addressed & (1 << 4) else value_189._fields[4])
                            value_191 = _Cell(value_190)
                            _roots.operands[-1].append(value_191)
                            value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_191)
                            _roots.operands[-1].append(value_192)
                            value_187 = value_192
                        else:
                            value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_193)
                            value_187 = value_193
                        _roots.operands[0].append(value_187)
                        return value_187
                else:
                    pass
            with _roots.heap.statement_context:
                value_194 = local_t2p_l3996_fa46208a0f_2.get()
                value_195 = value_194 == "CharacterData"
                if value_195:
                    with _roots.heap.statement_context:
                        value_196 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_197 = value_196 == "length"
                        if value_197:
                            value_199 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_199)
                            if value_199 is None:
                                raise PortableFault(1, None)
                            value_200 = value_199.get()
                            _roots.operands[-1].append(value_200)
                            value_201 = (value_200._fields[4].get() if value_200._addressed & (1 << 4) else value_200._fields[4])
                            value_202 = _roots.keep(len(value_201.encode('utf-16-le')) // 2)
                            value_203 = int(value_202) & ((1 << 64) - 1)
                            value_204 = float(value_203)
                            value_205 = _Cell(value_204)
                            _roots.operands[-1].append(value_205)
                            value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_205)
                            _roots.operands[-1].append(value_206)
                            value_198 = value_206
                        else:
                            value_207 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_207)
                            if value_207 is None:
                                raise PortableFault(1, None)
                            value_208 = value_207.get()
                            _roots.operands[-1].append(value_208)
                            value_209 = (value_208._fields[4].get() if value_208._addressed & (1 << 4) else value_208._fields[4])
                            value_210 = _Cell(value_209)
                            _roots.operands[-1].append(value_210)
                            value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_210)
                            _roots.operands[-1].append(value_211)
                            value_198 = value_211
                        _roots.operands[0].append(value_198)
                        return value_198
                else:
                    pass
            with _roots.heap.statement_context:
                value_212 = local_t2p_l3996_fa46208a0f_2.get()
                value_213 = value_212 == "Node"
                if value_213:
                    with _roots.heap.statement_context:
                        value_214 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_215 = value_214 == "parentNode"
                        if value_215:
                            with _roots.heap.statement_context:
                                value_216 = local_t2p_l3994_9c532acf9c_0.get()
                                _roots.operands[-1].append(value_216)
                                value_217 = _Cell(value_216)
                                _roots.operands[-1].append(value_217)
                                value_218 = local_t2p_l4001_1b599e42f1_82.get()
                                _roots.operands[-1].append(value_218)
                                if value_218 is None:
                                    raise PortableFault(1, None)
                                value_219 = value_218.get()
                                _roots.operands[-1].append(value_219)
                                value_220 = (value_219._fields[5].get() if value_219._addressed & (1 << 5) else value_219._fields[5])
                                value_221 = _Cell(value_220)
                                _roots.operands[-1].append(value_221)
                                value_222 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_217, value_221)
                                _roots.operands[-1].append(value_222)
                                _roots.operands[0].append(value_222)
                                return value_222
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_223 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_224 = value_223 == "parentElement"
                        if value_224:
                            with _roots.heap.statement_context:
                                value_225 = local_t2p_l3994_9c532acf9c_0.get()
                                _roots.operands[-1].append(value_225)
                                value_226 = _Cell(value_225)
                                _roots.operands[-1].append(value_226)
                                value_227 = local_t2p_l4001_1b599e42f1_82.get()
                                _roots.operands[-1].append(value_227)
                                if value_227 is None:
                                    raise PortableFault(1, None)
                                value_228 = value_227.get()
                                _roots.operands[-1].append(value_228)
                                value_229 = (value_228._fields[5].get() if value_228._addressed & (1 << 5) else value_228._fields[5])
                                value_230 = value_229 >= 0.0
                                value_231 = value_230
                                if value_230:
                                    value_232 = local_t2p_l3994_9c532acf9c_0.get()
                                    _roots.operands[-1].append(value_232)
                                    if value_232 is None:
                                        raise PortableFault(1, None)
                                    value_233 = value_232.get()
                                    _roots.operands[-1].append(value_233)
                                    value_234 = (value_233._fields[0].get() if value_233._addressed & (1 << 0) else value_233._fields[0])
                                    _roots.operands[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _roots.operands[-1].append(value_235)
                                    value_236 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_236)
                                    if value_236 is None:
                                        raise PortableFault(1, None)
                                    value_237 = value_236.get()
                                    _roots.operands[-1].append(value_237)
                                    value_238 = (value_237._fields[5].get() if value_237._addressed & (1 << 5) else value_237._fields[5])
                                    value_239 = _Cell(value_238)
                                    _roots.operands[-1].append(value_239)
                                    value_240 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_235, value_239)
                                    _roots.operands[-1].append(value_240)
                                    if value_240 is None:
                                        raise PortableFault(1, None)
                                    value_241 = value_240.get()
                                    _roots.operands[-1].append(value_241)
                                    value_242 = (value_241._fields[2].get() if value_241._addressed & (1 << 2) else value_241._fields[2])
                                    value_243 = value_242 != ""
                                    value_231 = value_243
                                if value_231:
                                    value_245 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_245)
                                    if value_245 is None:
                                        raise PortableFault(1, None)
                                    value_246 = value_245.get()
                                    _roots.operands[-1].append(value_246)
                                    value_247 = (value_246._fields[5].get() if value_246._addressed & (1 << 5) else value_246._fields[5])
                                    value_244 = value_247
                                else:
                                    value_248 = _roots.keep(-(1.0))
                                    value_244 = value_248
                                value_249 = _Cell(value_244)
                                _roots.operands[-1].append(value_249)
                                value_250 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_226, value_249)
                                _roots.operands[-1].append(value_250)
                                _roots.operands[0].append(value_250)
                                return value_250
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_251 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_252 = value_251 == "ownerDocument"
                        if value_252:
                            with _roots.heap.statement_context:
                                value_253 = local_t2p_l4000_3044614cec_74
                                value_254 = value_253 == 0.0
                                if value_254:
                                    value_256 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                    _roots.operands[-1].append(value_256)
                                    value_255 = value_256
                                else:
                                    value_257 = local_t2p_l3994_9c532acf9c_0.get()
                                    _roots.operands[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _roots.operands[-1].append(value_258)
                                    value_259 = _Cell(0.0)
                                    _roots.operands[-1].append(value_259)
                                    value_260 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_258, value_259)
                                    _roots.operands[-1].append(value_260)
                                    value_255 = value_260
                                _roots.operands[0].append(value_255)
                                return value_255
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_261 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_262 = value_261 == "firstChild"
                        value_263 = value_262
                        if not value_262:
                            value_264 = local_t2p_l3997_04cf8d28bd_3.get()
                            value_265 = value_264 == "lastChild"
                            value_263 = value_265
                        if value_263:
                            with _roots.heap.statement_context:
                                value_266 = local_t2p_l3994_9c532acf9c_0.get()
                                _roots.operands[-1].append(value_266)
                                value_267 = _Cell(value_266)
                                _roots.operands[-1].append(value_267)
                                value_268 = local_t2p_l4001_1b599e42f1_82.get()
                                _roots.operands[-1].append(value_268)
                                if value_268 is None:
                                    raise PortableFault(1, None)
                                value_269 = value_268.get()
                                _roots.operands[-1].append(value_269)
                                value_270 = (value_269._fields[6].get() if value_269._addressed & (1 << 6) else value_269._fields[6])
                                _roots.operands[-1].append(value_270)
                                if value_270 is None:
                                    raise PortableFault(1, None)
                                value_271 = value_270.get()
                                _roots.operands[-1].append(value_271)
                                value_272 = _roots.keep(len(value_271.cells))
                                value_273 = int(value_272) & ((1 << 64) - 1)
                                value_274 = float(value_273)
                                value_275 = value_274 == 0.0
                                if value_275:
                                    value_277 = _roots.keep(-(1.0))
                                    value_276 = value_277
                                else:
                                    value_278 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_278)
                                    if value_278 is None:
                                        raise PortableFault(1, None)
                                    value_279 = value_278.get()
                                    _roots.operands[-1].append(value_279)
                                    value_280 = (value_279._fields[6].get() if value_279._addressed & (1 << 6) else value_279._fields[6])
                                    _roots.operands[-1].append(value_280)
                                    if value_280 is None:
                                        raise PortableFault(1, None)
                                    value_281 = value_280.get()
                                    _roots.operands[-1].append(value_281)
                                    value_282 = local_t2p_l3997_04cf8d28bd_3.get()
                                    value_283 = value_282 == "firstChild"
                                    if value_283:
                                        value_284 = 0.0
                                    else:
                                        value_285 = local_t2p_l4001_1b599e42f1_82.get()
                                        _roots.operands[-1].append(value_285)
                                        if value_285 is None:
                                            raise PortableFault(1, None)
                                        value_286 = value_285.get()
                                        _roots.operands[-1].append(value_286)
                                        value_287 = (value_286._fields[6].get() if value_286._addressed & (1 << 6) else value_286._fields[6])
                                        _roots.operands[-1].append(value_287)
                                        if value_287 is None:
                                            raise PortableFault(1, None)
                                        value_288 = value_287.get()
                                        _roots.operands[-1].append(value_288)
                                        value_289 = _roots.keep(len(value_288.cells))
                                        value_290 = int(value_289) & ((1 << 64) - 1)
                                        value_291 = float(value_290)
                                        value_292 = value_291 - 1.0
                                        value_284 = value_292
                                    value_293 = _roots.keep(value_284)
                                    if math.isnan(value_293):
                                        value_293 = 0
                                    elif math.isinf(value_293):
                                        value_293 = ((1 << 64) - 1) if value_293 > 0 else 0
                                    else:
                                        value_293 = int(value_293)
                                    value_294 = int(value_293) & ((1 << 64) - 1)
                                    if value_294 < 0 or value_294 >= len(value_281.cells):
                                        raise PortableFault(1, None)
                                    value_295 = value_281.cells[value_294].get()
                                    value_276 = value_295
                                value_296 = _Cell(value_276)
                                _roots.operands[-1].append(value_296)
                                value_297 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_267, value_296)
                                _roots.operands[-1].append(value_297)
                                _roots.operands[0].append(value_297)
                                return value_297
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_298 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_299 = value_298 == "nextSibling"
                        value_300 = value_299
                        if not value_299:
                            value_301 = local_t2p_l3997_04cf8d28bd_3.get()
                            value_302 = value_301 == "previousSibling"
                            value_300 = value_302
                        if value_300:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_303 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_303)
                                    if value_303 is None:
                                        raise PortableFault(1, None)
                                    value_304 = value_303.get()
                                    _roots.operands[-1].append(value_304)
                                    value_305 = (value_304._fields[5].get() if value_304._addressed & (1 << 5) else value_304._fields[5])
                                    value_306 = value_305 < 0.0
                                    if value_306:
                                        def value_307():
                                            nonlocal local_t2p_l4000_3044614cec_74
                                            with _roots.heap.statement_context:
                                                value_308 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                                _roots.operands[-1].append(value_308)
                                                raise _Return(value_308)
                                        value_307()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_309 = local_t2p_l3994_9c532acf9c_0.get()
                                    _roots.operands[-1].append(value_309)
                                    if value_309 is None:
                                        raise PortableFault(1, None)
                                    value_310 = value_309.get()
                                    _roots.operands[-1].append(value_310)
                                    value_311 = (value_310._fields[0].get() if value_310._addressed & (1 << 0) else value_310._fields[0])
                                    _roots.operands[-1].append(value_311)
                                    value_312 = _Cell(value_311)
                                    _roots.operands[-1].append(value_312)
                                    value_313 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_313)
                                    if value_313 is None:
                                        raise PortableFault(1, None)
                                    value_314 = value_313.get()
                                    _roots.operands[-1].append(value_314)
                                    value_315 = (value_314._fields[5].get() if value_314._addressed & (1 << 5) else value_314._fields[5])
                                    value_316 = _Cell(value_315)
                                    _roots.operands[-1].append(value_316)
                                    value_317 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_312, value_316)
                                    _roots.operands[-1].append(value_317)
                                    if value_317 is None:
                                        raise PortableFault(1, None)
                                    value_318 = value_317.get()
                                    _roots.operands[-1].append(value_318)
                                    value_319 = (value_318._fields[6].get() if value_318._addressed & (1 << 6) else value_318._fields[6])
                                    _roots.operands[-1].append(value_319)
                                    local_t2p_l4003_dbf1d8ee0a_319 = _roots.bind(_Cell(value_319))
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l4004_caf91903fd_320 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_322 = local_t2p_l4004_caf91903fd_320
                                                value_323 = local_t2p_l4003_dbf1d8ee0a_319.get()
                                                if value_323 is None:
                                                    raise PortableFault(1, None)
                                                value_324 = value_323.get()
                                                value_325 = len(value_324.cells)
                                                value_326 = int(value_325) & ((1 << 64) - 1)
                                                value_327 = float(value_326)
                                                value_328 = value_322 < value_327
                                                value_329 = value_328
                                            finally:
                                                _roots.heap.poll()
                                            if not value_329:
                                                break
                                            try:
                                                def value_330():
                                                    nonlocal local_t2p_l4000_3044614cec_74, local_t2p_l4004_caf91903fd_320
                                                    with _roots.heap.statement_context:
                                                        value_331 = local_t2p_l4003_dbf1d8ee0a_319.get()
                                                        _roots.operands[-1].append(value_331)
                                                        if value_331 is None:
                                                            raise PortableFault(1, None)
                                                        value_332 = value_331.get()
                                                        _roots.operands[-1].append(value_332)
                                                        value_333 = local_t2p_l4004_caf91903fd_320
                                                        value_334 = _roots.keep(value_333)
                                                        if math.isnan(value_334):
                                                            value_334 = 0
                                                        elif math.isinf(value_334):
                                                            value_334 = ((1 << 64) - 1) if value_334 > 0 else 0
                                                        else:
                                                            value_334 = int(value_334)
                                                        value_335 = int(value_334) & ((1 << 64) - 1)
                                                        if value_335 < 0 or value_335 >= len(value_332.cells):
                                                            raise PortableFault(1, None)
                                                        value_336 = value_332.cells[value_335].get()
                                                        value_337 = local_t2p_l4000_3044614cec_74
                                                        value_338 = value_336 == value_337
                                                        if value_338:
                                                            with _roots.heap.statement_context:
                                                                value_339 = local_t2p_l3997_04cf8d28bd_3.get()
                                                                value_340 = value_339 == "nextSibling"
                                                                if value_340:
                                                                    value_342 = local_t2p_l4004_caf91903fd_320
                                                                    value_343 = value_342 + 1.0
                                                                    value_341 = value_343
                                                                else:
                                                                    value_344 = local_t2p_l4004_caf91903fd_320
                                                                    value_345 = value_344 - 1.0
                                                                    value_341 = value_345
                                                                local_t2p_l4005_6fb07e0453_345 = value_341
                                                            with _roots.heap.statement_context:
                                                                value_347 = local_t2p_l3994_9c532acf9c_0.get()
                                                                _roots.operands[-1].append(value_347)
                                                                value_348 = _Cell(value_347)
                                                                _roots.operands[-1].append(value_348)
                                                                value_349 = local_t2p_l4005_6fb07e0453_345
                                                                value_350 = value_349 >= 0.0
                                                                value_351 = value_350
                                                                if value_350:
                                                                    value_352 = local_t2p_l4005_6fb07e0453_345
                                                                    value_353 = local_t2p_l4003_dbf1d8ee0a_319.get()
                                                                    _roots.operands[-1].append(value_353)
                                                                    if value_353 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_354 = value_353.get()
                                                                    _roots.operands[-1].append(value_354)
                                                                    value_355 = _roots.keep(len(value_354.cells))
                                                                    value_356 = int(value_355) & ((1 << 64) - 1)
                                                                    value_357 = float(value_356)
                                                                    value_358 = value_352 < value_357
                                                                    value_351 = value_358
                                                                if value_351:
                                                                    value_360 = local_t2p_l4003_dbf1d8ee0a_319.get()
                                                                    _roots.operands[-1].append(value_360)
                                                                    if value_360 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_361 = value_360.get()
                                                                    _roots.operands[-1].append(value_361)
                                                                    value_362 = local_t2p_l4005_6fb07e0453_345
                                                                    value_363 = _roots.keep(value_362)
                                                                    if math.isnan(value_363):
                                                                        value_363 = 0
                                                                    elif math.isinf(value_363):
                                                                        value_363 = ((1 << 64) - 1) if value_363 > 0 else 0
                                                                    else:
                                                                        value_363 = int(value_363)
                                                                    value_364 = int(value_363) & ((1 << 64) - 1)
                                                                    if value_364 < 0 or value_364 >= len(value_361.cells):
                                                                        raise PortableFault(1, None)
                                                                    value_365 = value_361.cells[value_364].get()
                                                                    value_359 = value_365
                                                                else:
                                                                    value_366 = _roots.keep(-(1.0))
                                                                    value_359 = value_366
                                                                value_367 = _Cell(value_359)
                                                                _roots.operands[-1].append(value_367)
                                                                value_368 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_348, value_367)
                                                                _roots.operands[-1].append(value_368)
                                                                raise _Return(value_368)
                                                        else:
                                                            pass
                                                value_330()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_369():
                                                    nonlocal local_t2p_l4000_3044614cec_74, local_t2p_l4004_caf91903fd_320
                                                    try:
                                                        value_370 = local_t2p_l4004_caf91903fd_320
                                                        value_371 = value_370 + 1.0
                                                        local_t2p_l4004_caf91903fd_320 = value_371
                                                    finally:
                                                        _roots.heap.poll()
                                                value_369()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_372 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                    _roots.operands[-1].append(value_372)
                                    _roots.operands[0].append(value_372)
                                    return value_372
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_373 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_374 = value_373 == "isConnected"
                        if value_374:
                            try:
                                value_375 = local_t2p_l4000_3044614cec_74
                                local_t2p_l4006_57ce7a561d_375 = value_375
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                while True:
                                    try:
                                        value_377 = local_t2p_l4006_57ce7a561d_375
                                        value_378 = value_377 >= 0.0
                                        value_379 = value_378
                                    finally:
                                        _roots.heap.poll()
                                    if not value_379:
                                        break
                                    try:
                                        def value_380():
                                            nonlocal local_t2p_l4000_3044614cec_74, local_t2p_l4006_57ce7a561d_375
                                            with _roots.heap.statement_context:
                                                value_381 = local_t2p_l4006_57ce7a561d_375
                                                value_382 = value_381 == 0.0
                                                if value_382:
                                                    with _roots.heap.statement_context:
                                                        value_383 = _Cell(True)
                                                        _roots.operands[-1].append(value_383)
                                                        value_384 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_383)
                                                        _roots.operands[-1].append(value_384)
                                                        raise _Return(value_384)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_385 = local_t2p_l3994_9c532acf9c_0.get()
                                                _roots.operands[-1].append(value_385)
                                                if value_385 is None:
                                                    raise PortableFault(1, None)
                                                value_386 = value_385.get()
                                                _roots.operands[-1].append(value_386)
                                                value_387 = (value_386._fields[0].get() if value_386._addressed & (1 << 0) else value_386._fields[0])
                                                _roots.operands[-1].append(value_387)
                                                value_388 = _Cell(value_387)
                                                _roots.operands[-1].append(value_388)
                                                value_389 = local_t2p_l4006_57ce7a561d_375
                                                value_390 = _Cell(value_389)
                                                _roots.operands[-1].append(value_390)
                                                value_391 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_388, value_390)
                                                _roots.operands[-1].append(value_391)
                                                if value_391 is None:
                                                    raise PortableFault(1, None)
                                                value_392 = value_391.get()
                                                _roots.operands[-1].append(value_392)
                                                value_393 = (value_392._fields[5].get() if value_392._addressed & (1 << 5) else value_392._fields[5])
                                                local_t2p_l4006_57ce7a561d_375 = value_393
                                        value_380()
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
                            with _roots.heap.statement_context:
                                value_394 = _Cell(False)
                                _roots.operands[-1].append(value_394)
                                value_395 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_394)
                                _roots.operands[-1].append(value_395)
                                _roots.operands[0].append(value_395)
                                return value_395
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_396 = local_t2p_l3997_04cf8d28bd_3.get()
                        value_397 = value_396 == "nodeName"
                        if value_397:
                            with _roots.heap.statement_context:
                                value_398 = local_t2p_l4001_1b599e42f1_82.get()
                                _roots.operands[-1].append(value_398)
                                if value_398 is None:
                                    raise PortableFault(1, None)
                                value_399 = value_398.get()
                                _roots.operands[-1].append(value_399)
                                value_400 = (value_399._fields[1].get() if value_399._addressed & (1 << 1) else value_399._fields[1])
                                value_401 = value_400 == "#documentType"
                                if value_401:
                                    with _roots.heap.statement_context:
                                        value_402 = local_t2p_l3994_9c532acf9c_0.get()
                                        _roots.operands[-1].append(value_402)
                                        if value_402 is None:
                                            raise PortableFault(1, None)
                                        value_403 = value_402.get()
                                        _roots.operands[-1].append(value_403)
                                        value_404 = (value_403._fields[0].get() if value_403._addressed & (1 << 0) else value_403._fields[0])
                                        _roots.operands[-1].append(value_404)
                                        if value_404 is None:
                                            raise PortableFault(1, None)
                                        value_405 = value_404.get()
                                        _roots.operands[-1].append(value_405)
                                        value_406 = (value_405._fields[2].get() if value_405._addressed & (1 << 2) else value_405._fields[2])
                                        _roots.operands[-1].append(value_406)
                                        value_407 = _storage._copy_37f69ecb266d05(value_406, False)
                                        _roots.operands[-1].append(value_407)
                                        value_408 = _Cell(value_407)
                                        _roots.operands[-1].append(value_408)
                                        value_409 = _Cell("nodes")
                                        _roots.operands[-1].append(value_409)
                                        value_410 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_408, value_409)
                                        _roots.operands[-1].append(value_410)
                                        value_411 = _Cell(value_410)
                                        _roots.operands[-1].append(value_411)
                                        value_412 = local_t2p_l4000_3044614cec_74
                                        value_413 = _Cell(value_412)
                                        _roots.operands[-1].append(value_413)
                                        value_414 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGetIndex_45605____5ae85d8a28(state, value_411, value_413)
                                        _roots.operands[-1].append(value_414)
                                        value_415 = _Cell(value_414)
                                        _roots.operands[-1].append(value_415)
                                        value_416 = _Cell("doctype")
                                        _roots.operands[-1].append(value_416)
                                        value_417 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_415, value_416)
                                        _roots.operands[-1].append(value_417)
                                        value_418 = _Cell(value_417)
                                        _roots.operands[-1].append(value_418)
                                        value_419 = _Cell("name")
                                        _roots.operands[-1].append(value_419)
                                        value_420 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_418, value_419)
                                        _roots.operands[-1].append(value_420)
                                        _roots.operands[0].append(value_420)
                                        return value_420
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_421 = local_t2p_l4001_1b599e42f1_82.get()
                                _roots.operands[-1].append(value_421)
                                if value_421 is None:
                                    raise PortableFault(1, None)
                                value_422 = value_421.get()
                                _roots.operands[-1].append(value_422)
                                value_423 = (value_422._fields[2].get() if value_422._addressed & (1 << 2) else value_422._fields[2])
                                value_424 = value_423 != ""
                                value_425 = value_424
                                if value_424:
                                    value_426 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_426)
                                    if value_426 is None:
                                        raise PortableFault(1, None)
                                    value_427 = value_426.get()
                                    _roots.operands[-1].append(value_427)
                                    value_428 = (value_427._fields[3].get() if value_427._addressed & (1 << 3) else value_427._fields[3])
                                    value_429 = value_428 == "http://www.w3.org/1999/xhtml"
                                    value_425 = value_429
                                if value_425:
                                    value_431 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_431)
                                    if value_431 is None:
                                        raise PortableFault(1, None)
                                    value_432 = value_431.get()
                                    _roots.operands[-1].append(value_432)
                                    value_433 = (value_432._fields[1].get() if value_432._addressed & (1 << 1) else value_432._fields[1])
                                    value_434 = _Cell(value_433)
                                    _roots.operands[-1].append(value_434)
                                    value_435 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba(state, value_434)
                                    value_430 = value_435
                                else:
                                    value_436 = local_t2p_l4001_1b599e42f1_82.get()
                                    _roots.operands[-1].append(value_436)
                                    if value_436 is None:
                                        raise PortableFault(1, None)
                                    value_437 = value_436.get()
                                    _roots.operands[-1].append(value_437)
                                    value_438 = (value_437._fields[1].get() if value_437._addressed & (1 << 1) else value_437._fields[1])
                                    value_430 = value_438
                                value_439 = _Cell(value_430)
                                _roots.operands[-1].append(value_439)
                                value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_439)
                                _roots.operands[-1].append(value_440)
                                _roots.operands[0].append(value_440)
                                return value_440
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_441 = local_t2p_l3996_fa46208a0f_2.get()
                value_442 = value_441 == "Element"
                value_443 = value_442
                if value_442:
                    value_444 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_445 = value_444 == "tagName"
                    value_443 = value_445
                if value_443:
                    with _roots.heap.statement_context:
                        value_446 = local_t2p_l4001_1b599e42f1_82.get()
                        _roots.operands[-1].append(value_446)
                        if value_446 is None:
                            raise PortableFault(1, None)
                        value_447 = value_446.get()
                        _roots.operands[-1].append(value_447)
                        value_448 = (value_447._fields[3].get() if value_447._addressed & (1 << 3) else value_447._fields[3])
                        value_449 = value_448 == "http://www.w3.org/1999/xhtml"
                        if value_449:
                            value_451 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_451)
                            if value_451 is None:
                                raise PortableFault(1, None)
                            value_452 = value_451.get()
                            _roots.operands[-1].append(value_452)
                            value_453 = (value_452._fields[1].get() if value_452._addressed & (1 << 1) else value_452._fields[1])
                            value_454 = _Cell(value_453)
                            _roots.operands[-1].append(value_454)
                            value_455 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiUp_43ac20a8ba(state, value_454)
                            value_450 = value_455
                        else:
                            value_456 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_456)
                            if value_456 is None:
                                raise PortableFault(1, None)
                            value_457 = value_456.get()
                            _roots.operands[-1].append(value_457)
                            value_458 = (value_457._fields[1].get() if value_457._addressed & (1 << 1) else value_457._fields[1])
                            value_450 = value_458
                        value_459 = _Cell(value_450)
                        _roots.operands[-1].append(value_459)
                        value_460 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_459)
                        _roots.operands[-1].append(value_460)
                        _roots.operands[0].append(value_460)
                        return value_460
                else:
                    pass
            with _roots.heap.statement_context:
                value_461 = local_t2p_l3996_fa46208a0f_2.get()
                value_462 = value_461 == "Element"
                value_463 = value_462
                if value_462:
                    value_464 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_465 = value_464 == "prefix"
                    value_463 = value_465
                if value_463:
                    with _roots.heap.statement_context:
                        value_466 = local_t2p_l4001_1b599e42f1_82.get()
                        _roots.operands[-1].append(value_466)
                        if value_466 is None:
                            raise PortableFault(1, None)
                        value_467 = value_466.get()
                        _roots.operands[-1].append(value_467)
                        value_468 = (value_467._fields[1].get() if value_467._addressed & (1 << 1) else value_467._fields[1])
                        value_469 = _Cell(value_468)
                        _roots.operands[-1].append(value_469)
                        value_470 = local_t2p_l4001_1b599e42f1_82.get()
                        _roots.operands[-1].append(value_470)
                        if value_470 is None:
                            raise PortableFault(1, None)
                        value_471 = value_470.get()
                        _roots.operands[-1].append(value_471)
                        value_472 = (value_471._fields[2].get() if value_471._addressed & (1 << 2) else value_471._fields[2])
                        value_473 = _Cell(value_472)
                        _roots.operands[-1].append(value_473)
                        value_474 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsBrowserPre_83c9dcd86f(state, value_469, value_473)
                        local_t2p_l4007_d9d2f253e9_474 = value_474
                    with _roots.heap.statement_context:
                        value_476 = local_t2p_l4007_d9d2f253e9_474
                        value_477 = value_476 == ""
                        if value_477:
                            value_479 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_479)
                            value_478 = value_479
                        else:
                            value_480 = local_t2p_l4007_d9d2f253e9_474
                            value_481 = _Cell(value_480)
                            _roots.operands[-1].append(value_481)
                            value_482 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_481)
                            _roots.operands[-1].append(value_482)
                            value_478 = value_482
                        _roots.operands[0].append(value_478)
                        return value_478
                else:
                    pass
            with _roots.heap.statement_context:
                value_483 = local_t2p_l3996_fa46208a0f_2.get()
                value_484 = value_483 == "Element"
                value_485 = value_484
                if value_484:
                    value_486 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_487 = value_486 == "namespaceURI"
                    value_485 = value_487
                if value_485:
                    with _roots.heap.statement_context:
                        value_488 = local_t2p_l4001_1b599e42f1_82.get()
                        _roots.operands[-1].append(value_488)
                        if value_488 is None:
                            raise PortableFault(1, None)
                        value_489 = value_488.get()
                        _roots.operands[-1].append(value_489)
                        value_490 = (value_489._fields[3].get() if value_489._addressed & (1 << 3) else value_489._fields[3])
                        value_491 = value_490 == ""
                        if value_491:
                            value_493 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                            _roots.operands[-1].append(value_493)
                            value_492 = value_493
                        else:
                            value_494 = local_t2p_l4001_1b599e42f1_82.get()
                            _roots.operands[-1].append(value_494)
                            if value_494 is None:
                                raise PortableFault(1, None)
                            value_495 = value_494.get()
                            _roots.operands[-1].append(value_495)
                            value_496 = (value_495._fields[3].get() if value_495._addressed & (1 << 3) else value_495._fields[3])
                            value_497 = _Cell(value_496)
                            _roots.operands[-1].append(value_497)
                            value_498 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_497)
                            _roots.operands[-1].append(value_498)
                            value_492 = value_498
                        _roots.operands[0].append(value_492)
                        return value_492
                else:
                    pass
            with _roots.heap.statement_context:
                value_499 = local_t2p_l3996_fa46208a0f_2.get()
                value_500 = value_499 == "Element"
                value_501 = value_500
                if value_500:
                    value_502 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_503 = value_502 == "localName"
                    value_501 = value_503
                if value_501:
                    with _roots.heap.statement_context:
                        value_504 = local_t2p_l4001_1b599e42f1_82.get()
                        _roots.operands[-1].append(value_504)
                        if value_504 is None:
                            raise PortableFault(1, None)
                        value_505 = value_504.get()
                        _roots.operands[-1].append(value_505)
                        value_506 = (value_505._fields[2].get() if value_505._addressed & (1 << 2) else value_505._fields[2])
                        value_507 = _Cell(value_506)
                        _roots.operands[-1].append(value_507)
                        value_508 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_507)
                        _roots.operands[-1].append(value_508)
                        _roots.operands[0].append(value_508)
                        return value_508
                else:
                    pass
            with _roots.heap.statement_context:
                value_509 = local_t2p_l3996_fa46208a0f_2.get()
                value_510 = value_509 == "Element"
                value_511 = value_510
                if value_510:
                    value_512 = local_t2p_l3997_04cf8d28bd_3.get()
                    value_513 = value_512 == "id"
                    value_511 = value_513
                if value_511:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_514 = local_t2p_l3994_9c532acf9c_0.get()
                            _roots.operands[-1].append(value_514)
                            if value_514 is None:
                                raise PortableFault(1, None)
                            value_515 = value_514.get()
                            _roots.operands[-1].append(value_515)
                            value_516 = (value_515._fields[0].get() if value_515._addressed & (1 << 0) else value_515._fields[0])
                            _roots.operands[-1].append(value_516)
                            value_517 = _Cell(value_516)
                            _roots.operands[-1].append(value_517)
                            value_518 = local_t2p_l4000_3044614cec_74
                            value_519 = _Cell(value_518)
                            _roots.operands[-1].append(value_519)
                            value_520 = _Cell("id")
                            _roots.operands[-1].append(value_520)
                            value_521 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_517, value_519, value_520)
                            _roots.operands[-1].append(value_521)
                            local_t2p_l4008_046f2d74c6_521 = _roots.bind(_Cell(value_521))
                        with _roots.heap.statement_context:
                            value_523 = local_t2p_l4008_046f2d74c6_521.get()
                            _roots.operands[-1].append(value_523)
                            value_524 = _storage._read_tag_37f69ecb266d05(value_523, _roots.operands[-1])
                            value_525 = value_524 == 1
                            if value_525:
                                value_527 = _Cell("")
                                _roots.operands[-1].append(value_527)
                                value_528 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_527)
                                _roots.operands[-1].append(value_528)
                                value_526 = value_528
                            else:
                                value_529 = local_t2p_l4008_046f2d74c6_521.get()
                                _roots.operands[-1].append(value_529)
                                value_530 = _storage._copy_37f69ecb266d05(value_529, False)
                                _roots.operands[-1].append(value_530)
                                value_526 = value_530
                            _roots.operands[0].append(value_526)
                            return value_526
                else:
                    pass
            with _roots.heap.statement_context:
                value_531 = local_t2p_l3996_fa46208a0f_2.get()
                value_532 = "t2p: original DOM getter is not admitted: " + value_531
                value_533 = value_532 + "."
                value_534 = local_t2p_l3997_04cf8d28bd_3.get()
                value_535 = value_533 + value_534
                value_536 = _Cell(value_535)
                _roots.operands[-1].append(value_536)
                value_537 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_536)
                _roots.operands[-1].append(value_537)
                _roots.operands[0].append(value_537)
                return value_537
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_dom_ts_gettable_6544____9be99cb330(state, local_t2p_l4009_cdf33ca5a2_0, local_t2p_l4010_b5252ddb4f_1) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_gettable_6544____9be99cb330"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l4009_cdf33ca5a2_0.get()
            value_4 = value_3 == "Document"
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l4010_b5252ddb4f_1.get()
                value_7 = value_6 == "documentElement"
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l4010_b5252ddb4f_1.get()
                    value_10 = value_9 == "head"
                    value_8 = value_10
                value_11 = value_8
                if not value_8:
                    value_12 = local_t2p_l4010_b5252ddb4f_1.get()
                    value_13 = value_12 == "body"
                    value_11 = value_13
                value_14 = value_11
                if not value_11:
                    value_15 = local_t2p_l4010_b5252ddb4f_1.get()
                    value_16 = value_15 == "defaultView"
                    value_14 = value_16
                value_5 = value_14
            value_17 = value_5
            if not value_5:
                value_18 = local_t2p_l4009_cdf33ca5a2_0.get()
                value_19 = value_18 == "Node"
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l4010_b5252ddb4f_1.get()
                    value_22 = value_21 == "nodeType"
                    value_23 = value_22
                    if not value_22:
                        value_24 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_25 = value_24 == "textContent"
                        value_23 = value_25
                    value_26 = value_23
                    if not value_23:
                        value_27 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_28 = value_27 == "nodeValue"
                        value_26 = value_28
                    value_29 = value_26
                    if not value_26:
                        value_30 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_31 = value_30 == "parentNode"
                        value_29 = value_31
                    value_32 = value_29
                    if not value_29:
                        value_33 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_34 = value_33 == "parentElement"
                        value_32 = value_34
                    value_35 = value_32
                    if not value_32:
                        value_36 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_37 = value_36 == "ownerDocument"
                        value_35 = value_37
                    value_38 = value_35
                    if not value_35:
                        value_39 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_40 = value_39 == "firstChild"
                        value_38 = value_40
                    value_41 = value_38
                    if not value_38:
                        value_42 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_43 = value_42 == "lastChild"
                        value_41 = value_43
                    value_44 = value_41
                    if not value_41:
                        value_45 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_46 = value_45 == "nextSibling"
                        value_44 = value_46
                    value_47 = value_44
                    if not value_44:
                        value_48 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_49 = value_48 == "previousSibling"
                        value_47 = value_49
                    value_50 = value_47
                    if not value_47:
                        value_51 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_52 = value_51 == "isConnected"
                        value_50 = value_52
                    value_53 = value_50
                    if not value_50:
                        value_54 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_55 = value_54 == "nodeName"
                        value_53 = value_55
                    value_20 = value_53
                value_17 = value_20
            value_56 = value_17
            if not value_17:
                value_57 = local_t2p_l4009_cdf33ca5a2_0.get()
                value_58 = value_57 == "Element"
                value_59 = value_58
                if value_58:
                    value_60 = local_t2p_l4010_b5252ddb4f_1.get()
                    value_61 = value_60 == "id"
                    value_62 = value_61
                    if not value_61:
                        value_63 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_64 = value_63 == "tagName"
                        value_62 = value_64
                    value_65 = value_62
                    if not value_62:
                        value_66 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_67 = value_66 == "namespaceURI"
                        value_65 = value_67
                    value_68 = value_65
                    if not value_65:
                        value_69 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_70 = value_69 == "localName"
                        value_68 = value_70
                    value_71 = value_68
                    if not value_68:
                        value_72 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_73 = value_72 == "prefix"
                        value_71 = value_73
                    value_59 = value_71
                value_56 = value_59
            value_74 = value_56
            if not value_56:
                value_75 = local_t2p_l4009_cdf33ca5a2_0.get()
                value_76 = value_75 == "CharacterData"
                value_77 = value_76
                if value_76:
                    value_78 = local_t2p_l4010_b5252ddb4f_1.get()
                    value_79 = value_78 == "data"
                    value_80 = value_79
                    if not value_79:
                        value_81 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_82 = value_81 == "length"
                        value_80 = value_82
                    value_77 = value_80
                value_74 = value_77
            value_83 = value_74
            if not value_74:
                value_84 = local_t2p_l4009_cdf33ca5a2_0.get()
                value_85 = value_84 == "DOMException"
                value_86 = value_85
                if value_85:
                    value_87 = local_t2p_l4010_b5252ddb4f_1.get()
                    value_88 = value_87 == "name"
                    value_89 = value_88
                    if not value_88:
                        value_90 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_91 = value_90 == "message"
                        value_89 = value_91
                    value_92 = value_89
                    if not value_89:
                        value_93 = local_t2p_l4010_b5252ddb4f_1.get()
                        value_94 = value_93 == "code"
                        value_92 = value_94
                    value_86 = value_92
                value_83 = value_86
            _leaf_result = value_83
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4009_cdf33ca5a2_0, local_t2p_l4010_b5252ddb4f_1, _leaf_result))

def fn_t2p_rt_browser_dom_ts_methodKnown_7203___9bd468e59b(state, local_t2p_l4011_c61b790fac_0, local_t2p_l4012_59799e1755_1) -> bool:
    "Generated function: fn_t2p_rt_browser_dom_ts_methodKnown_7203___9bd468e59b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l4011_c61b790fac_0.get()
            value_4 = value_3 == "Document"
            value_5 = value_4
            if value_4:
                value_6 = local_t2p_l4012_59799e1755_1.get()
                value_7 = value_6 == "getElementById"
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l4012_59799e1755_1.get()
                    value_10 = value_9 == "createElement"
                    value_8 = value_10
                value_11 = value_8
                if not value_8:
                    value_12 = local_t2p_l4012_59799e1755_1.get()
                    value_13 = value_12 == "createElementNS"
                    value_11 = value_13
                value_14 = value_11
                if not value_11:
                    value_15 = local_t2p_l4012_59799e1755_1.get()
                    value_16 = value_15 == "createTextNode"
                    value_14 = value_16
                value_17 = value_14
                if not value_14:
                    value_18 = local_t2p_l4012_59799e1755_1.get()
                    value_19 = value_18 == "createDocumentFragment"
                    value_17 = value_19
                value_5 = value_17
            value_20 = value_5
            if not value_5:
                value_21 = local_t2p_l4011_c61b790fac_0.get()
                value_22 = value_21 == "Element"
                value_23 = value_22
                if value_22:
                    value_24 = local_t2p_l4012_59799e1755_1.get()
                    value_25 = value_24 == "getAttribute"
                    value_26 = value_25
                    if not value_25:
                        value_27 = local_t2p_l4012_59799e1755_1.get()
                        value_28 = value_27 == "hasAttribute"
                        value_26 = value_28
                    value_29 = value_26
                    if not value_26:
                        value_30 = local_t2p_l4012_59799e1755_1.get()
                        value_31 = value_30 == "setAttribute"
                        value_29 = value_31
                    value_32 = value_29
                    if not value_29:
                        value_33 = local_t2p_l4012_59799e1755_1.get()
                        value_34 = value_33 == "removeAttribute"
                        value_32 = value_34
                    value_35 = value_32
                    if not value_32:
                        value_36 = local_t2p_l4012_59799e1755_1.get()
                        value_37 = value_36 == "toggleAttribute"
                        value_35 = value_37
                    value_23 = value_35
                value_20 = value_23
            value_38 = value_20
            if not value_20:
                value_39 = local_t2p_l4011_c61b790fac_0.get()
                value_40 = value_39 == "Node"
                value_41 = value_40
                if value_40:
                    value_42 = local_t2p_l4012_59799e1755_1.get()
                    value_43 = value_42 == "appendChild"
                    value_44 = value_43
                    if not value_43:
                        value_45 = local_t2p_l4012_59799e1755_1.get()
                        value_46 = value_45 == "insertBefore"
                        value_44 = value_46
                    value_47 = value_44
                    if not value_44:
                        value_48 = local_t2p_l4012_59799e1755_1.get()
                        value_49 = value_48 == "removeChild"
                        value_47 = value_49
                    value_41 = value_47
                value_38 = value_41
            _leaf_result = value_38
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4011_c61b790fac_0, local_t2p_l4012_59799e1755_1, _leaf_result))

_linked_fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8 = False
def fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8(state, local_t2p_l4013_213f19be97_0, local_t2p_l4014_ca4dec885d_1, local_t2p_l4015_896f53eff5_2, local_t2p_l4016_97cbceb547_3, local_t2p_l4017_fed8cff19c_4) -> float:
    "Generated function: fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8"
    global _linked_fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8, unit_232313f05355, unit_73e301235121, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8 = True
    with state._heap.frame(state, (local_t2p_l4013_213f19be97_0, local_t2p_l4014_ca4dec885d_1, local_t2p_l4015_896f53eff5_2, local_t2p_l4016_97cbceb547_3, local_t2p_l4017_fed8cff19c_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4015_896f53eff5_2.get()
                value_7 = value_6
                if value_6:
                    value_8 = local_t2p_l4014_ca4dec885d_1.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = _storage._read_tag_37f69ecb266d05(value_8, _roots.operands[-1])
                    value_10 = value_9 == 1
                    value_11 = value_10
                    if not value_10:
                        value_12 = local_t2p_l4014_ca4dec885d_1.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                        value_14 = value_13 == 0
                        value_11 = value_14
                    value_7 = value_11
                if value_7:
                    try:
                        value_15 = -(1.0)
                        return value_15
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4018_88131d7806_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l4018_88131d7806_15
                            value_18 = local_t2p_l4013_213f19be97_0.get()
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
                            _roots.heap.poll()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l4013_213f19be97_0.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = (value_28._fields[4].get() if value_28._addressed & (1 << 4) else value_28._fields[4])
                                _roots.operands[-1].append(value_29)
                                if value_29 is None:
                                    raise PortableFault(1, None)
                                value_30 = value_29.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l4018_88131d7806_15
                                value_32 = _roots.keep(value_31)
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
                                _roots.operands[-1].append(value_34)
                                value_35 = _storage._read_tag_37f69ecb266d05(value_34, _roots.operands[-1])
                                value_36 = value_35 == 6
                                value_37 = value_36
                                if value_36:
                                    value_38 = local_t2p_l4013_213f19be97_0.get()
                                    _roots.operands[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _roots.operands[-1].append(value_39)
                                    value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                                    _roots.operands[-1].append(value_40)
                                    if value_40 is None:
                                        raise PortableFault(1, None)
                                    value_41 = value_40.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = local_t2p_l4018_88131d7806_15
                                    value_43 = _roots.keep(value_42)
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
                                    _roots.operands[-1].append(value_45)
                                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = local_t2p_l4014_ca4dec885d_1.get()
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_47, value_50)
                                    value_37 = value_51
                                if value_37:
                                    try:
                                        value_52 = local_t2p_l4018_88131d7806_15
                                        return value_52
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_53 = local_t2p_l4018_88131d7806_15
                                value_54 = value_53 + 1.0
                                local_t2p_l4018_88131d7806_15 = value_54
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_55 = local_t2p_l4014_ca4dec885d_1.get()
                _roots.operands[-1].append(value_55)
                value_56 = _storage._read_tag_37f69ecb266d05(value_55, _roots.operands[-1])
                value_57 = value_56 == 6
                value_58 = value_57
                if value_57:
                    value_59 = local_t2p_l4014_ca4dec885d_1.get()
                    _roots.operands[-1].append(value_59)
                    if value_59.tag != 6:
                        raise PortableFault(1, None)
                    value_60 = value_59._read(0)
                    _roots.operands[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _roots.operands[-1].append(value_61)
                    value_62 = (value_61._fields[5].get() if value_61._addressed & (1 << 5) else value_61._fields[5])
                    _roots.operands[-1].append(value_62)
                    value_63 = _storage._copy_798546d244897c(value_62, False)
                    _roots.operands[-1].append(value_63)
                    value_64 = value_63.tag
                    value_65 = value_64 == 35
                    value_58 = value_65
                if value_58:
                    with _roots.heap.statement_context:
                        value_66 = _Cell("t2p: cross-document insertion/adoption requires its original protocol")
                        _roots.operands[-1].append(value_66)
                        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_66)
                        _roots.operands[-1].append(value_67)
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l4017_fed8cff19c_4.get()
                value_69 = value_68 + "parameter "
                with _roots.heap.scope_context:
                    try:
                        value_70 = local_t2p_l4016_97cbceb547_3.get()
                        local_t2p_l4019_610aa29589_70 = value_70
                    finally:
                        _roots.heap.poll()
                    value_72 = local_t2p_l4019_610aa29589_70
                    value_73 = value_72 == 0.0
                    if value_73:
                        value_74 = "0"
                    else:
                        value_75 = local_t2p_l4019_610aa29589_70
                        value_76 = _roots.keep(_t2p_float_text(value_75, 64, "Decimal"))
                        value_74 = value_76
                    value_77 = _roots.keep(value_74)
                value_78 = value_69 + value_77
                value_79 = value_78 + " is not of type 'Node'."
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_80)
                _roots.operands[-1].append(value_81)
            try:
                value_82 = -(1.0)
                return value_82
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_method_8187____33ee5bde3d = False
def fn_t2p_rt_browser_dom_ts_method_8187____33ee5bde3d(state, local_t2p_l4020_efd975959a_0, local_t2p_l4021_19f52cd4ee_1, local_t2p_l4022_dc8992304b_2, local_t2p_l4023_23c687c7b5_3, local_t2p_l4024_f129c921a3_4):
    "Generated function: fn_t2p_rt_browser_dom_ts_method_8187____33ee5bde3d"
    global _linked_fn_t2p_rt_browser_dom_ts_method_8187____33ee5bde3d, unit_3e8550d7330a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_aae94d9c4648, unit_bc6bfd611a40, unit_c5fed1039dd5, unit_d4a918f8e741, unit_e4b3e2c7752e, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_dom_ts_method_8187____33ee5bde3d:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        from pcc_web.runtime.units.runtime_source import browser_namespace_379bd08760 as unit_e4b3e2c7752e
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_dom_ts_method_8187____33ee5bde3d = True
    with state._heap.frame(state, (local_t2p_l4020_efd975959a_0, local_t2p_l4021_19f52cd4ee_1, local_t2p_l4022_dc8992304b_2, local_t2p_l4023_23c687c7b5_3, local_t2p_l4024_f129c921a3_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4020_efd975959a_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4021_19f52cd4ee_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4023_23c687c7b5_3.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_7, value_10, value_12)
                local_t2p_l4025_1d416618bb_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4023_23c687c7b5_3.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l4024_f129c921a3_4.get()
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserMethod_5d9f5034e9(state, value_16, value_18)
                local_t2p_l4026_e2bfe6575d_19 = value_19
            with _roots.heap.statement_context:
                value_21 = local_t2p_l4024_f129c921a3_4.get()
                value_22 = value_21 == "createDocumentFragment"
                if value_22:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_25)
                        if value_25 is None:
                            raise PortableFault(1, None)
                        value_26 = value_25.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateFragment_1_ab68e013d2(state, value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_24, value_30)
                        _roots.operands[-1].append(value_31)
                        raise _Return(value_31)
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l4022_dc8992304b_2.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l4024_f129c921a3_4.get()
                value_35 = value_34 == "setAttribute"
                value_36 = value_35
                if not value_35:
                    value_37 = local_t2p_l4024_f129c921a3_4.get()
                    value_38 = value_37 == "insertBefore"
                    value_36 = value_38
                value_39 = value_36
                if not value_36:
                    value_40 = local_t2p_l4024_f129c921a3_4.get()
                    value_41 = value_40 == "createElementNS"
                    value_39 = value_41
                if value_39:
                    value_42 = 2.0
                else:
                    value_42 = 1.0
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l4026_e2bfe6575d_19
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserRequir_52bdbb7613(state, value_33, value_43, value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l4023_23c687c7b5_3.get()
                value_48 = value_47 == "Document"
                value_49 = value_48
                if value_48:
                    value_50 = local_t2p_l4024_f129c921a3_4.get()
                    value_51 = value_50 == "createElementNS"
                    value_49 = value_51
                if value_49:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_52 = local_t2p_l4022_dc8992304b_2.get()
                            _roots.operands[-1].append(value_52)
                            if value_52 is None:
                                raise PortableFault(1, None)
                            value_53 = value_52.get()
                            _roots.operands[-1].append(value_53)
                            value_54 = _roots.keep(0.0)
                            if math.isnan(value_54):
                                value_54 = 0
                            elif math.isinf(value_54):
                                value_54 = ((1 << 64) - 1) if value_54 > 0 else 0
                            else:
                                value_54 = int(value_54)
                            value_55 = int(value_54) & ((1 << 64) - 1)
                            if value_55 < 0 or value_55 >= len(value_53.cells):
                                raise PortableFault(1, None)
                            value_56 = value_53.cells[value_55].get()
                            _roots.operands[-1].append(value_56)
                            value_57 = _storage._read_tag_37f69ecb266d05(value_56, _roots.operands[-1])
                            value_58 = value_57 == 1
                            value_59 = value_58
                            if not value_58:
                                value_60 = local_t2p_l4022_dc8992304b_2.get()
                                _roots.operands[-1].append(value_60)
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _roots.operands[-1].append(value_61)
                                value_62 = _roots.keep(0.0)
                                if math.isnan(value_62):
                                    value_62 = 0
                                elif math.isinf(value_62):
                                    value_62 = ((1 << 64) - 1) if value_62 > 0 else 0
                                else:
                                    value_62 = int(value_62)
                                value_63 = int(value_62) & ((1 << 64) - 1)
                                if value_63 < 0 or value_63 >= len(value_61.cells):
                                    raise PortableFault(1, None)
                                value_64 = value_61.cells[value_63].get()
                                _roots.operands[-1].append(value_64)
                                value_65 = _storage._read_tag_37f69ecb266d05(value_64, _roots.operands[-1])
                                value_66 = value_65 == 0
                                value_59 = value_66
                            if value_59:
                                value_67 = ""
                            else:
                                value_68 = local_t2p_l4022_dc8992304b_2.get()
                                _roots.operands[-1].append(value_68)
                                if value_68 is None:
                                    raise PortableFault(1, None)
                                value_69 = value_68.get()
                                _roots.operands[-1].append(value_69)
                                value_70 = _roots.keep(0.0)
                                if math.isnan(value_70):
                                    value_70 = 0
                                elif math.isinf(value_70):
                                    value_70 = ((1 << 64) - 1) if value_70 > 0 else 0
                                else:
                                    value_70 = int(value_70)
                                value_71 = int(value_70) & ((1 << 64) - 1)
                                if value_71 < 0 or value_71 >= len(value_69.cells):
                                    raise PortableFault(1, None)
                                value_72 = value_69.cells[value_71].get()
                                _roots.operands[-1].append(value_72)
                                value_73 = _storage._copy_37f69ecb266d05(value_72, False)
                                _roots.operands[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                value_75 = local_t2p_l4026_e2bfe6575d_19
                                value_76 = _Cell(value_75)
                                _roots.operands[-1].append(value_76)
                                value_77 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_74, value_76)
                                value_67 = value_77
                            local_t2p_l4027_06e90fddc7_77 = value_67
                        with _roots.heap.statement_context:
                            value_79 = local_t2p_l4022_dc8992304b_2.get()
                            _roots.operands[-1].append(value_79)
                            if value_79 is None:
                                raise PortableFault(1, None)
                            value_80 = value_79.get()
                            _roots.operands[-1].append(value_80)
                            value_81 = _roots.keep(1.0)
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
                            _roots.operands[-1].append(value_83)
                            value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                            _roots.operands[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = local_t2p_l4026_e2bfe6575d_19
                            value_87 = _Cell(value_86)
                            _roots.operands[-1].append(value_87)
                            value_88 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_85, value_87)
                            local_t2p_l4028_2bf7fb68eb_88 = value_88
                        with _roots.heap.statement_context:
                            value_90 = local_t2p_l4022_dc8992304b_2.get()
                            _roots.operands[-1].append(value_90)
                            if value_90 is None:
                                raise PortableFault(1, None)
                            value_91 = value_90.get()
                            _roots.operands[-1].append(value_91)
                            value_92 = _roots.keep(len(value_91.cells))
                            value_93 = int(value_92) & ((1 << 64) - 1)
                            value_94 = float(value_93)
                            value_95 = value_94 > 2.0
                            value_96 = value_95
                            if value_95:
                                value_97 = local_t2p_l4022_dc8992304b_2.get()
                                _roots.operands[-1].append(value_97)
                                if value_97 is None:
                                    raise PortableFault(1, None)
                                value_98 = value_97.get()
                                _roots.operands[-1].append(value_98)
                                value_99 = _roots.keep(2.0)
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
                                _roots.operands[-1].append(value_101)
                                value_102 = _storage._read_tag_37f69ecb266d05(value_101, _roots.operands[-1])
                                value_103 = value_102 != 0
                                value_96 = value_103
                            value_104 = value_96
                            if value_96:
                                value_105 = local_t2p_l4022_dc8992304b_2.get()
                                _roots.operands[-1].append(value_105)
                                if value_105 is None:
                                    raise PortableFault(1, None)
                                value_106 = value_105.get()
                                _roots.operands[-1].append(value_106)
                                value_107 = _roots.keep(2.0)
                                if math.isnan(value_107):
                                    value_107 = 0
                                elif math.isinf(value_107):
                                    value_107 = ((1 << 64) - 1) if value_107 > 0 else 0
                                else:
                                    value_107 = int(value_107)
                                value_108 = int(value_107) & ((1 << 64) - 1)
                                if value_108 < 0 or value_108 >= len(value_106.cells):
                                    raise PortableFault(1, None)
                                value_109 = value_106.cells[value_108].get()
                                _roots.operands[-1].append(value_109)
                                value_110 = _storage._read_tag_37f69ecb266d05(value_109, _roots.operands[-1])
                                value_111 = value_110 != 1
                                value_104 = value_111
                            if value_104:
                                with _roots.heap.statement_context:
                                    value_112 = _Cell("t2p: namespace creation options/custom elements need original dictionary admission")
                                    _roots.operands[-1].append(value_112)
                                    value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_112)
                                    _roots.operands[-1].append(value_113)
                                    raise _Return(value_113)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_114 = local_t2p_l4028_2bf7fb68eb_88
                            value_115 = _Cell(value_114)
                            _roots.operands[-1].append(value_115)
                            value_116 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsBrowserQua_a133206cc7(state, value_115)
                            _roots.operands[-1].append(value_116)
                            local_t2p_l4029_c1ef29d10a_116 = _roots.bind(_Cell(value_116))
                        with _roots.heap.statement_context:
                            value_118 = local_t2p_l4029_c1ef29d10a_116.get()
                            _roots.operands[-1].append(value_118)
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            _roots.operands[-1].append(value_119)
                            value_120 = (value_119._fields[2].get() if value_119._addressed & (1 << 2) else value_119._fields[2])
                            value_121 = value_120 != ""
                            if value_121:
                                with _roots.heap.statement_context:
                                    value_122 = local_t2p_l4020_efd975959a_0.get()
                                    _roots.operands[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _roots.operands[-1].append(value_123)
                                    value_124 = _Cell("InvalidCharacterError")
                                    _roots.operands[-1].append(value_124)
                                    value_125 = local_t2p_l4026_e2bfe6575d_19
                                    value_126 = local_t2p_l4029_c1ef29d10a_116.get()
                                    _roots.operands[-1].append(value_126)
                                    if value_126 is None:
                                        raise PortableFault(1, None)
                                    value_127 = value_126.get()
                                    _roots.operands[-1].append(value_127)
                                    value_128 = (value_127._fields[2].get() if value_127._addressed & (1 << 2) else value_127._fields[2])
                                    value_129 = value_125 + value_128
                                    value_130 = _Cell(value_129)
                                    _roots.operands[-1].append(value_130)
                                    value_131 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_123, value_124, value_130)
                                    _roots.operands[-1].append(value_131)
                                    raise _Thrown("_exception_37f69ecb266d05", value_131, True)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_132 = local_t2p_l4027_06e90fddc7_77
                            value_133 = _Cell(value_132)
                            _roots.operands[-1].append(value_133)
                            value_134 = local_t2p_l4029_c1ef29d10a_116.get()
                            _roots.operands[-1].append(value_134)
                            if value_134 is None:
                                raise PortableFault(1, None)
                            value_135 = value_134.get()
                            _roots.operands[-1].append(value_135)
                            value_136 = (value_135._fields[0].get() if value_135._addressed & (1 << 0) else value_135._fields[0])
                            value_137 = _Cell(value_136)
                            _roots.operands[-1].append(value_137)
                            value_138 = local_t2p_l4028_2bf7fb68eb_88
                            value_139 = _Cell(value_138)
                            _roots.operands[-1].append(value_139)
                            value_140 = unit_e4b3e2c7752e.fn_t2p_rt_browser_namespace_ts_jsBrowserNam_152490b49f(state, value_133, value_137, value_139)
                            value_141 = _roots.keep(not (value_140))
                            if value_141:
                                with _roots.heap.statement_context:
                                    value_142 = local_t2p_l4020_efd975959a_0.get()
                                    _roots.operands[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _Cell("NamespaceError")
                                    _roots.operands[-1].append(value_144)
                                    value_145 = local_t2p_l4026_e2bfe6575d_19
                                    value_146 = value_145 + "The namespace URI provided ('"
                                    value_147 = local_t2p_l4027_06e90fddc7_77
                                    value_148 = value_146 + value_147
                                    value_149 = value_148 + "') is not valid for the qualified name provided ('"
                                    value_150 = local_t2p_l4028_2bf7fb68eb_88
                                    value_151 = value_149 + value_150
                                    value_152 = value_151 + "')."
                                    value_153 = _Cell(value_152)
                                    _roots.operands[-1].append(value_153)
                                    value_154 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_143, value_144, value_153)
                                    _roots.operands[-1].append(value_154)
                                    raise _Thrown("_exception_37f69ecb266d05", value_154, True)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_155 = local_t2p_l4027_06e90fddc7_77
                            value_156 = value_155 == "http://www.w3.org/2000/svg"
                            value_157 = value_156
                            if value_156:
                                value_158 = local_t2p_l4029_c1ef29d10a_116.get()
                                _roots.operands[-1].append(value_158)
                                if value_158 is None:
                                    raise PortableFault(1, None)
                                value_159 = value_158.get()
                                _roots.operands[-1].append(value_159)
                                value_160 = (value_159._fields[1].get() if value_159._addressed & (1 << 1) else value_159._fields[1])
                                value_161 = _Cell(value_160)
                                _roots.operands[-1].append(value_161)
                                value_162 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domSvgInt_cc9764a222(state, value_161)
                                value_163 = value_162 == ""
                                value_157 = value_163
                            if value_157:
                                with _roots.heap.statement_context:
                                    value_164 = local_t2p_l4029_c1ef29d10a_116.get()
                                    _roots.operands[-1].append(value_164)
                                    if value_164 is None:
                                        raise PortableFault(1, None)
                                    value_165 = value_164.get()
                                    _roots.operands[-1].append(value_165)
                                    value_166 = (value_165._fields[1].get() if value_165._addressed & (1 << 1) else value_165._fields[1])
                                    value_167 = "t2p: SVG construction needs the selected native interface: " + value_166
                                    value_168 = _Cell(value_167)
                                    _roots.operands[-1].append(value_168)
                                    value_169 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_168)
                                    _roots.operands[-1].append(value_169)
                                    raise _Return(value_169)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_170 = local_t2p_l4027_06e90fddc7_77
                            value_171 = value_170 == "http://www.w3.org/1999/xhtml"
                            value_172 = value_171
                            if value_171:
                                value_173 = local_t2p_l4029_c1ef29d10a_116.get()
                                _roots.operands[-1].append(value_173)
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _roots.operands[-1].append(value_174)
                                value_175 = (value_174._fields[1].get() if value_174._addressed & (1 << 1) else value_174._fields[1])
                                value_176 = _Cell(value_175)
                                _roots.operands[-1].append(value_176)
                                value_177 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domHtmlIn_45f7a45680(state, value_176)
                                value_178 = value_177 == ""
                                value_172 = value_178
                            value_179 = value_172
                            if value_172:
                                value_180 = local_t2p_l4029_c1ef29d10a_116.get()
                                _roots.operands[-1].append(value_180)
                                if value_180 is None:
                                    raise PortableFault(1, None)
                                value_181 = value_180.get()
                                _roots.operands[-1].append(value_181)
                                value_182 = (value_181._fields[1].get() if value_181._addressed & (1 << 1) else value_181._fields[1])
                                value_183 = value_182 != "DIV"
                                value_179 = value_183
                            if value_179:
                                with _roots.heap.statement_context:
                                    value_184 = local_t2p_l4029_c1ef29d10a_116.get()
                                    _roots.operands[-1].append(value_184)
                                    if value_184 is None:
                                        raise PortableFault(1, None)
                                    value_185 = value_184.get()
                                    _roots.operands[-1].append(value_185)
                                    value_186 = (value_185._fields[1].get() if value_185._addressed & (1 << 1) else value_185._fields[1])
                                    value_187 = "t2p: HTML namespace construction needs the selected native interface: " + value_186
                                    value_188 = _Cell(value_187)
                                    _roots.operands[-1].append(value_188)
                                    value_189 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_188)
                                    _roots.operands[-1].append(value_189)
                                    raise _Return(value_189)
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_190 = local_t2p_l4020_efd975959a_0.get()
                            _roots.operands[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _roots.operands[-1].append(value_191)
                            value_192 = local_t2p_l4020_efd975959a_0.get()
                            _roots.operands[-1].append(value_192)
                            if value_192 is None:
                                raise PortableFault(1, None)
                            value_193 = value_192.get()
                            _roots.operands[-1].append(value_193)
                            value_194 = (value_193._fields[0].get() if value_193._addressed & (1 << 0) else value_193._fields[0])
                            _roots.operands[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _roots.operands[-1].append(value_195)
                            value_196 = local_t2p_l4028_2bf7fb68eb_88
                            value_197 = _Cell(value_196)
                            _roots.operands[-1].append(value_197)
                            value_198 = local_t2p_l4029_c1ef29d10a_116.get()
                            _roots.operands[-1].append(value_198)
                            if value_198 is None:
                                raise PortableFault(1, None)
                            value_199 = value_198.get()
                            _roots.operands[-1].append(value_199)
                            value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                            value_201 = _Cell(value_200)
                            _roots.operands[-1].append(value_201)
                            value_202 = local_t2p_l4027_06e90fddc7_77
                            value_203 = _Cell(value_202)
                            _roots.operands[-1].append(value_203)
                            value_204 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateQualifiedE_1ae6407191(state, value_195, value_197, value_201, value_203)
                            value_205 = _Cell(value_204)
                            _roots.operands[-1].append(value_205)
                            value_206 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_191, value_205)
                            _roots.operands[-1].append(value_206)
                            raise _Return(value_206)
                else:
                    pass
            with _roots.heap.statement_context:
                value_207 = local_t2p_l4023_23c687c7b5_3.get()
                value_208 = value_207 == "Node"
                if value_208:
                    with _roots.heap.statement_context:
                        value_209 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _roots.operands[-1].append(value_210)
                        value_211 = local_t2p_l4022_dc8992304b_2.get()
                        _roots.operands[-1].append(value_211)
                        if value_211 is None:
                            raise PortableFault(1, None)
                        value_212 = value_211.get()
                        _roots.operands[-1].append(value_212)
                        value_213 = _roots.keep(0.0)
                        if math.isnan(value_213):
                            value_213 = 0
                        elif math.isinf(value_213):
                            value_213 = ((1 << 64) - 1) if value_213 > 0 else 0
                        else:
                            value_213 = int(value_213)
                        value_214 = int(value_213) & ((1 << 64) - 1)
                        if value_214 < 0 or value_214 >= len(value_212.cells):
                            raise PortableFault(1, None)
                        value_215 = value_212.cells[value_214].get()
                        _roots.operands[-1].append(value_215)
                        value_216 = _storage._copy_37f69ecb266d05(value_215, False)
                        _roots.operands[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _roots.operands[-1].append(value_217)
                        value_218 = _Cell(False)
                        _roots.operands[-1].append(value_218)
                        value_219 = _Cell(1.0)
                        _roots.operands[-1].append(value_219)
                        value_220 = local_t2p_l4026_e2bfe6575d_19
                        value_221 = _Cell(value_220)
                        _roots.operands[-1].append(value_221)
                        value_222 = fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8(state, value_210, value_217, value_218, value_219, value_221)
                        local_t2p_l4030_06ea4d9bad_222 = value_222
                    with _roots.heap.statement_context:
                        value_224 = local_t2p_l4024_f129c921a3_4.get()
                        value_225 = value_224 == "insertBefore"
                        if value_225:
                            value_227 = local_t2p_l4020_efd975959a_0.get()
                            _roots.operands[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _roots.operands[-1].append(value_228)
                            value_229 = local_t2p_l4022_dc8992304b_2.get()
                            _roots.operands[-1].append(value_229)
                            if value_229 is None:
                                raise PortableFault(1, None)
                            value_230 = value_229.get()
                            _roots.operands[-1].append(value_230)
                            value_231 = _roots.keep(1.0)
                            if math.isnan(value_231):
                                value_231 = 0
                            elif math.isinf(value_231):
                                value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                            else:
                                value_231 = int(value_231)
                            value_232 = int(value_231) & ((1 << 64) - 1)
                            if value_232 < 0 or value_232 >= len(value_230.cells):
                                raise PortableFault(1, None)
                            value_233 = value_230.cells[value_232].get()
                            _roots.operands[-1].append(value_233)
                            value_234 = _storage._copy_37f69ecb266d05(value_233, False)
                            _roots.operands[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _roots.operands[-1].append(value_235)
                            value_236 = _Cell(True)
                            _roots.operands[-1].append(value_236)
                            value_237 = _Cell(2.0)
                            _roots.operands[-1].append(value_237)
                            value_238 = local_t2p_l4026_e2bfe6575d_19
                            value_239 = _Cell(value_238)
                            _roots.operands[-1].append(value_239)
                            value_240 = fn_t2p_rt_browser_dom_ts_nodeArgument_7637__0d2f40dcc8(state, value_228, value_235, value_236, value_237, value_239)
                            value_226 = value_240
                        else:
                            value_241 = _roots.keep(-(1.0))
                            value_226 = value_241
                        local_t2p_l4031_c2581fdbaf_241 = value_226
                    with _roots.heap.statement_context:
                        value_243 = local_t2p_l4024_f129c921a3_4.get()
                        value_244 = value_243 == "removeChild"
                        if value_244:
                            value_246 = local_t2p_l4020_efd975959a_0.get()
                            _roots.operands[-1].append(value_246)
                            if value_246 is None:
                                raise PortableFault(1, None)
                            value_247 = value_246.get()
                            _roots.operands[-1].append(value_247)
                            value_248 = (value_247._fields[0].get() if value_247._addressed & (1 << 0) else value_247._fields[0])
                            _roots.operands[-1].append(value_248)
                            value_249 = _Cell(value_248)
                            _roots.operands[-1].append(value_249)
                            value_250 = local_t2p_l4025_1d416618bb_13
                            value_251 = _Cell(value_250)
                            _roots.operands[-1].append(value_251)
                            value_252 = local_t2p_l4030_06ea4d9bad_222
                            value_253 = _Cell(value_252)
                            _roots.operands[-1].append(value_253)
                            value_254 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomRemoveChild_5449_a40b5dd5eb(state, value_249, value_251, value_253)
                            value_245 = value_254
                        else:
                            value_255 = local_t2p_l4020_efd975959a_0.get()
                            _roots.operands[-1].append(value_255)
                            if value_255 is None:
                                raise PortableFault(1, None)
                            value_256 = value_255.get()
                            _roots.operands[-1].append(value_256)
                            value_257 = (value_256._fields[0].get() if value_256._addressed & (1 << 0) else value_256._fields[0])
                            _roots.operands[-1].append(value_257)
                            value_258 = _Cell(value_257)
                            _roots.operands[-1].append(value_258)
                            value_259 = local_t2p_l4025_1d416618bb_13
                            value_260 = _Cell(value_259)
                            _roots.operands[-1].append(value_260)
                            value_261 = local_t2p_l4030_06ea4d9bad_222
                            value_262 = _Cell(value_261)
                            _roots.operands[-1].append(value_262)
                            value_263 = local_t2p_l4031_c2581fdbaf_241
                            value_264 = _Cell(value_263)
                            _roots.operands[-1].append(value_264)
                            value_265 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomInsertBefore_379_0f90c7025b(state, value_258, value_260, value_262, value_264)
                            value_245 = value_265
                        local_t2p_l4032_d1822dac58_265 = value_245
                    with _roots.heap.statement_context:
                        value_267 = local_t2p_l4032_d1822dac58_265
                        value_268 = value_267 != ""
                        if value_268:
                            with _roots.heap.statement_context:
                                value_269 = local_t2p_l4032_d1822dac58_265
                                value_270 = value_269 == "HierarchyRequestError"
                                value_271 = value_270
                                if value_270:
                                    value_272 = local_t2p_l4020_efd975959a_0.get()
                                    _roots.operands[-1].append(value_272)
                                    if value_272 is None:
                                        raise PortableFault(1, None)
                                    value_273 = value_272.get()
                                    _roots.operands[-1].append(value_273)
                                    value_274 = (value_273._fields[0].get() if value_273._addressed & (1 << 0) else value_273._fields[0])
                                    _roots.operands[-1].append(value_274)
                                    value_275 = _Cell(value_274)
                                    _roots.operands[-1].append(value_275)
                                    value_276 = local_t2p_l4030_06ea4d9bad_222
                                    value_277 = _Cell(value_276)
                                    _roots.operands[-1].append(value_277)
                                    value_278 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_275, value_277)
                                    _roots.operands[-1].append(value_278)
                                    if value_278 is None:
                                        raise PortableFault(1, None)
                                    value_279 = value_278.get()
                                    _roots.operands[-1].append(value_279)
                                    value_280 = (value_279._fields[1].get() if value_279._addressed & (1 << 1) else value_279._fields[1])
                                    value_281 = value_280 == "#documentType"
                                    value_282 = value_281
                                    if not value_281:
                                        value_283 = local_t2p_l4020_efd975959a_0.get()
                                        _roots.operands[-1].append(value_283)
                                        if value_283 is None:
                                            raise PortableFault(1, None)
                                        value_284 = value_283.get()
                                        _roots.operands[-1].append(value_284)
                                        value_285 = (value_284._fields[0].get() if value_284._addressed & (1 << 0) else value_284._fields[0])
                                        _roots.operands[-1].append(value_285)
                                        value_286 = _Cell(value_285)
                                        _roots.operands[-1].append(value_286)
                                        value_287 = local_t2p_l4030_06ea4d9bad_222
                                        value_288 = _Cell(value_287)
                                        _roots.operands[-1].append(value_288)
                                        value_289 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_286, value_288)
                                        _roots.operands[-1].append(value_289)
                                        if value_289 is None:
                                            raise PortableFault(1, None)
                                        value_290 = value_289.get()
                                        _roots.operands[-1].append(value_290)
                                        value_291 = (value_290._fields[1].get() if value_290._addressed & (1 << 1) else value_290._fields[1])
                                        value_292 = value_291 == "#document"
                                        value_282 = value_292
                                    value_271 = value_282
                                if value_271:
                                    with _roots.heap.statement_context:
                                        value_293 = _Cell("t2p: Document/DocumentType insertion needs its original hierarchy diagnostic")
                                        _roots.operands[-1].append(value_293)
                                        value_294 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_293)
                                        _roots.operands[-1].append(value_294)
                                        raise _Return(value_294)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_295 = local_t2p_l4032_d1822dac58_265
                                value_296 = value_295 == "HierarchyRequestError"
                                if value_296:
                                    value_297 = "The new child element contains the parent."
                                else:
                                    value_298 = local_t2p_l4024_f129c921a3_4.get()
                                    value_299 = value_298 == "removeChild"
                                    if value_299:
                                        value_300 = "The node to be removed is not a child of this node."
                                    else:
                                        value_300 = "The node before which the new node is to be inserted is not a child of this node."
                                    value_297 = value_300
                                local_t2p_l4033_de467397e7_300 = value_297
                            with _roots.heap.statement_context:
                                value_302 = local_t2p_l4032_d1822dac58_265
                                value_303 = value_302 == "HierarchyRequestError"
                                value_304 = value_303
                                if value_303:
                                    value_305 = local_t2p_l4020_efd975959a_0.get()
                                    _roots.operands[-1].append(value_305)
                                    if value_305 is None:
                                        raise PortableFault(1, None)
                                    value_306 = value_305.get()
                                    _roots.operands[-1].append(value_306)
                                    value_307 = (value_306._fields[0].get() if value_306._addressed & (1 << 0) else value_306._fields[0])
                                    _roots.operands[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _roots.operands[-1].append(value_308)
                                    value_309 = local_t2p_l4025_1d416618bb_13
                                    value_310 = _Cell(value_309)
                                    _roots.operands[-1].append(value_310)
                                    value_311 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_308, value_310)
                                    _roots.operands[-1].append(value_311)
                                    if value_311 is None:
                                        raise PortableFault(1, None)
                                    value_312 = value_311.get()
                                    _roots.operands[-1].append(value_312)
                                    value_313 = (value_312._fields[2].get() if value_312._addressed & (1 << 2) else value_312._fields[2])
                                    value_314 = value_313 == ""
                                    value_304 = value_314
                                value_315 = value_304
                                if value_304:
                                    value_316 = local_t2p_l4020_efd975959a_0.get()
                                    _roots.operands[-1].append(value_316)
                                    if value_316 is None:
                                        raise PortableFault(1, None)
                                    value_317 = value_316.get()
                                    _roots.operands[-1].append(value_317)
                                    value_318 = (value_317._fields[0].get() if value_317._addressed & (1 << 0) else value_317._fields[0])
                                    _roots.operands[-1].append(value_318)
                                    value_319 = _Cell(value_318)
                                    _roots.operands[-1].append(value_319)
                                    value_320 = local_t2p_l4025_1d416618bb_13
                                    value_321 = _Cell(value_320)
                                    _roots.operands[-1].append(value_321)
                                    value_322 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_319, value_321)
                                    _roots.operands[-1].append(value_322)
                                    if value_322 is None:
                                        raise PortableFault(1, None)
                                    value_323 = value_322.get()
                                    _roots.operands[-1].append(value_323)
                                    value_324 = (value_323._fields[1].get() if value_323._addressed & (1 << 1) else value_323._fields[1])
                                    value_325 = value_324 != "#document-fragment"
                                    value_315 = value_325
                                if value_315:
                                    with _roots.heap.statement_context:
                                        value_326 = _Cell("t2p: this DOM hierarchy diagnostic needs its original node-kind protocol")
                                        _roots.operands[-1].append(value_326)
                                        value_327 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_326)
                                        _roots.operands[-1].append(value_327)
                                        raise _Return(value_327)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_328 = local_t2p_l4020_efd975959a_0.get()
                                _roots.operands[-1].append(value_328)
                                value_329 = _Cell(value_328)
                                _roots.operands[-1].append(value_329)
                                value_330 = local_t2p_l4032_d1822dac58_265
                                value_331 = _Cell(value_330)
                                _roots.operands[-1].append(value_331)
                                value_332 = local_t2p_l4026_e2bfe6575d_19
                                value_333 = local_t2p_l4033_de467397e7_300
                                value_334 = value_332 + value_333
                                value_335 = _Cell(value_334)
                                _roots.operands[-1].append(value_335)
                                value_336 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_329, value_331, value_335)
                                _roots.operands[-1].append(value_336)
                                raise _Thrown("_exception_37f69ecb266d05", value_336, True)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_337 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _roots.operands[-1].append(value_338)
                        value_339 = local_t2p_l4030_06ea4d9bad_222
                        value_340 = _Cell(value_339)
                        _roots.operands[-1].append(value_340)
                        value_341 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_338, value_340)
                        _roots.operands[-1].append(value_341)
                        raise _Return(value_341)
                else:
                    pass
            with _roots.heap.statement_context:
                value_342 = local_t2p_l4022_dc8992304b_2.get()
                _roots.operands[-1].append(value_342)
                if value_342 is None:
                    raise PortableFault(1, None)
                value_343 = value_342.get()
                _roots.operands[-1].append(value_343)
                value_344 = _roots.keep(0.0)
                if math.isnan(value_344):
                    value_344 = 0
                elif math.isinf(value_344):
                    value_344 = ((1 << 64) - 1) if value_344 > 0 else 0
                else:
                    value_344 = int(value_344)
                value_345 = int(value_344) & ((1 << 64) - 1)
                if value_345 < 0 or value_345 >= len(value_343.cells):
                    raise PortableFault(1, None)
                value_346 = value_343.cells[value_345].get()
                _roots.operands[-1].append(value_346)
                value_347 = _storage._copy_37f69ecb266d05(value_346, False)
                _roots.operands[-1].append(value_347)
                value_348 = _Cell(value_347)
                _roots.operands[-1].append(value_348)
                value_349 = local_t2p_l4026_e2bfe6575d_19
                value_350 = _Cell(value_349)
                _roots.operands[-1].append(value_350)
                value_351 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_348, value_350)
                local_t2p_l4034_243144205d_351 = value_351
            with _roots.heap.statement_context:
                value_353 = local_t2p_l4023_23c687c7b5_3.get()
                value_354 = value_353 == "Document"
                value_355 = value_354
                if value_354:
                    value_356 = local_t2p_l4024_f129c921a3_4.get()
                    value_357 = value_356 == "getElementById"
                    value_355 = value_357
                if value_355:
                    with _roots.heap.statement_context:
                        value_358 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_358)
                        value_359 = _Cell(value_358)
                        _roots.operands[-1].append(value_359)
                        value_360 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_360)
                        if value_360 is None:
                            raise PortableFault(1, None)
                        value_361 = value_360.get()
                        _roots.operands[-1].append(value_361)
                        value_362 = (value_361._fields[0].get() if value_361._addressed & (1 << 0) else value_361._fields[0])
                        _roots.operands[-1].append(value_362)
                        value_363 = _Cell(value_362)
                        _roots.operands[-1].append(value_363)
                        value_364 = local_t2p_l4034_243144205d_351
                        value_365 = _Cell(value_364)
                        _roots.operands[-1].append(value_365)
                        value_366 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetElementBy_ab933e799c(state, value_363, value_365)
                        value_367 = _Cell(value_366)
                        _roots.operands[-1].append(value_367)
                        value_368 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_359, value_367)
                        _roots.operands[-1].append(value_368)
                        raise _Return(value_368)
                else:
                    pass
            with _roots.heap.statement_context:
                value_369 = local_t2p_l4023_23c687c7b5_3.get()
                value_370 = value_369 == "Document"
                value_371 = value_370
                if value_370:
                    value_372 = local_t2p_l4024_f129c921a3_4.get()
                    value_373 = value_372 == "createTextNode"
                    value_371 = value_373
                if value_371:
                    with _roots.heap.statement_context:
                        value_374 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _roots.operands[-1].append(value_375)
                        value_376 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_376)
                        if value_376 is None:
                            raise PortableFault(1, None)
                        value_377 = value_376.get()
                        _roots.operands[-1].append(value_377)
                        value_378 = (value_377._fields[0].get() if value_377._addressed & (1 << 0) else value_377._fields[0])
                        _roots.operands[-1].append(value_378)
                        value_379 = _Cell(value_378)
                        _roots.operands[-1].append(value_379)
                        value_380 = local_t2p_l4034_243144205d_351
                        value_381 = _Cell(value_380)
                        _roots.operands[-1].append(value_381)
                        value_382 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateText_1229__09f5de320f(state, value_379, value_381)
                        value_383 = _Cell(value_382)
                        _roots.operands[-1].append(value_383)
                        value_384 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_375, value_383)
                        _roots.operands[-1].append(value_384)
                        raise _Return(value_384)
                else:
                    pass
            with _roots.heap.statement_context:
                value_385 = local_t2p_l4023_23c687c7b5_3.get()
                value_386 = value_385 == "Document"
                value_387 = value_386
                if value_386:
                    value_388 = local_t2p_l4024_f129c921a3_4.get()
                    value_389 = value_388 == "createElement"
                    value_387 = value_389
                if value_387:
                    with _roots.heap.statement_context:
                        value_390 = local_t2p_l4022_dc8992304b_2.get()
                        _roots.operands[-1].append(value_390)
                        if value_390 is None:
                            raise PortableFault(1, None)
                        value_391 = value_390.get()
                        _roots.operands[-1].append(value_391)
                        value_392 = _roots.keep(len(value_391.cells))
                        value_393 = int(value_392) & ((1 << 64) - 1)
                        value_394 = float(value_393)
                        value_395 = value_394 > 1.0
                        value_396 = value_395
                        if value_395:
                            value_397 = local_t2p_l4022_dc8992304b_2.get()
                            _roots.operands[-1].append(value_397)
                            if value_397 is None:
                                raise PortableFault(1, None)
                            value_398 = value_397.get()
                            _roots.operands[-1].append(value_398)
                            value_399 = _roots.keep(1.0)
                            if math.isnan(value_399):
                                value_399 = 0
                            elif math.isinf(value_399):
                                value_399 = ((1 << 64) - 1) if value_399 > 0 else 0
                            else:
                                value_399 = int(value_399)
                            value_400 = int(value_399) & ((1 << 64) - 1)
                            if value_400 < 0 or value_400 >= len(value_398.cells):
                                raise PortableFault(1, None)
                            value_401 = value_398.cells[value_400].get()
                            _roots.operands[-1].append(value_401)
                            value_402 = _storage._read_tag_37f69ecb266d05(value_401, _roots.operands[-1])
                            value_403 = value_402 != 0
                            value_396 = value_403
                        if value_396:
                            with _roots.heap.statement_context:
                                value_404 = _Cell("t2p: createElement options/custom elements need their original dictionary protocol")
                                _roots.operands[-1].append(value_404)
                                value_405 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_404)
                                _roots.operands[-1].append(value_405)
                                raise _Return(value_405)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_406 = local_t2p_l4034_243144205d_351
                        value_407 = _Cell(value_406)
                        _roots.operands[-1].append(value_407)
                        value_408 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserElemen_b23c751d1f(state, value_407)
                        value_409 = _roots.keep(not (value_408))
                        if value_409:
                            with _roots.heap.statement_context:
                                value_410 = local_t2p_l4020_efd975959a_0.get()
                                _roots.operands[-1].append(value_410)
                                value_411 = _Cell(value_410)
                                _roots.operands[-1].append(value_411)
                                value_412 = _Cell("InvalidCharacterError")
                                _roots.operands[-1].append(value_412)
                                value_413 = local_t2p_l4026_e2bfe6575d_19
                                value_414 = value_413 + "The tag name provided ('"
                                value_415 = local_t2p_l4034_243144205d_351
                                value_416 = value_414 + value_415
                                value_417 = value_416 + "') is not a valid name."
                                value_418 = _Cell(value_417)
                                _roots.operands[-1].append(value_418)
                                value_419 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_411, value_412, value_418)
                                _roots.operands[-1].append(value_419)
                                raise _Thrown("_exception_37f69ecb266d05", value_419, True)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_420 = local_t2p_l4034_243144205d_351
                        value_421 = _Cell(value_420)
                        _roots.operands[-1].append(value_421)
                        value_422 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_421)
                        local_t2p_l4035_c0d797d6c3_422 = value_422
                    with _roots.heap.statement_context:
                        value_424 = local_t2p_l4035_c0d797d6c3_422
                        value_425 = _Cell(value_424)
                        _roots.operands[-1].append(value_425)
                        value_426 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domHtmlIn_45f7a45680(state, value_425)
                        value_427 = value_426 == ""
                        if value_427:
                            with _roots.heap.statement_context:
                                value_428 = local_t2p_l4035_c0d797d6c3_422
                                value_429 = "t2p: createElement(" + value_428
                                value_430 = value_429 + ") requires its selected native interface and construction protocol"
                                value_431 = _Cell(value_430)
                                _roots.operands[-1].append(value_431)
                                value_432 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_431)
                                _roots.operands[-1].append(value_432)
                                raise _Return(value_432)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_433 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_433)
                        value_434 = _Cell(value_433)
                        _roots.operands[-1].append(value_434)
                        value_435 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_435)
                        if value_435 is None:
                            raise PortableFault(1, None)
                        value_436 = value_435.get()
                        _roots.operands[-1].append(value_436)
                        value_437 = (value_436._fields[0].get() if value_436._addressed & (1 << 0) else value_436._fields[0])
                        _roots.operands[-1].append(value_437)
                        value_438 = _Cell(value_437)
                        _roots.operands[-1].append(value_438)
                        value_439 = local_t2p_l4035_c0d797d6c3_422
                        value_440 = _Cell(value_439)
                        _roots.operands[-1].append(value_440)
                        value_441 = _Cell("http://www.w3.org/1999/xhtml")
                        _roots.operands[-1].append(value_441)
                        value_442 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomCreateElement_55_de19d38db9(state, value_438, value_440, value_441)
                        value_443 = _Cell(value_442)
                        _roots.operands[-1].append(value_443)
                        value_444 = fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, value_434, value_443)
                        _roots.operands[-1].append(value_444)
                        raise _Return(value_444)
                else:
                    pass
            with _roots.heap.statement_context:
                value_445 = local_t2p_l4024_f129c921a3_4.get()
                value_446 = value_445 == "setAttribute"
                if value_446:
                    value_448 = local_t2p_l4022_dc8992304b_2.get()
                    _roots.operands[-1].append(value_448)
                    if value_448 is None:
                        raise PortableFault(1, None)
                    value_449 = value_448.get()
                    _roots.operands[-1].append(value_449)
                    value_450 = _roots.keep(1.0)
                    if math.isnan(value_450):
                        value_450 = 0
                    elif math.isinf(value_450):
                        value_450 = ((1 << 64) - 1) if value_450 > 0 else 0
                    else:
                        value_450 = int(value_450)
                    value_451 = int(value_450) & ((1 << 64) - 1)
                    if value_451 < 0 or value_451 >= len(value_449.cells):
                        raise PortableFault(1, None)
                    value_452 = value_449.cells[value_451].get()
                    _roots.operands[-1].append(value_452)
                    value_453 = _storage._copy_37f69ecb266d05(value_452, False)
                    _roots.operands[-1].append(value_453)
                    value_454 = _Cell(value_453)
                    _roots.operands[-1].append(value_454)
                    value_455 = local_t2p_l4026_e2bfe6575d_19
                    value_456 = _Cell(value_455)
                    _roots.operands[-1].append(value_456)
                    value_457 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_454, value_456)
                    value_447 = value_457
                else:
                    value_447 = ""
                local_t2p_l4036_88f0d5de92_457 = value_447
            with _roots.heap.statement_context:
                value_459 = local_t2p_l4024_f129c921a3_4.get()
                value_460 = value_459 == "toggleAttribute"
                value_461 = value_460
                if value_460:
                    value_462 = local_t2p_l4022_dc8992304b_2.get()
                    _roots.operands[-1].append(value_462)
                    if value_462 is None:
                        raise PortableFault(1, None)
                    value_463 = value_462.get()
                    _roots.operands[-1].append(value_463)
                    value_464 = _roots.keep(len(value_463.cells))
                    value_465 = int(value_464) & ((1 << 64) - 1)
                    value_466 = float(value_465)
                    value_467 = value_466 > 1.0
                    value_461 = value_467
                if value_461:
                    value_469 = local_t2p_l4022_dc8992304b_2.get()
                    _roots.operands[-1].append(value_469)
                    if value_469 is None:
                        raise PortableFault(1, None)
                    value_470 = value_469.get()
                    _roots.operands[-1].append(value_470)
                    value_471 = _roots.keep(1.0)
                    if math.isnan(value_471):
                        value_471 = 0
                    elif math.isinf(value_471):
                        value_471 = ((1 << 64) - 1) if value_471 > 0 else 0
                    else:
                        value_471 = int(value_471)
                    value_472 = int(value_471) & ((1 << 64) - 1)
                    if value_472 < 0 or value_472 >= len(value_470.cells):
                        raise PortableFault(1, None)
                    value_473 = value_470.cells[value_472].get()
                    _roots.operands[-1].append(value_473)
                    value_474 = _storage._copy_37f69ecb266d05(value_473, False)
                    _roots.operands[-1].append(value_474)
                    value_475 = _Cell(value_474)
                    _roots.operands[-1].append(value_475)
                    value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_475)
                    if value_476:
                        value_477 = 1.0
                    else:
                        value_477 = 0.0
                    value_468 = value_477
                else:
                    value_478 = _roots.keep(-(1.0))
                    value_468 = value_478
                local_t2p_l4037_228cf01aed_478 = value_468
            with _roots.heap.statement_context:
                value_480 = local_t2p_l4024_f129c921a3_4.get()
                value_481 = value_480 == "setAttribute"
                value_482 = value_481
                if not value_481:
                    value_483 = local_t2p_l4024_f129c921a3_4.get()
                    value_484 = value_483 == "toggleAttribute"
                    value_482 = value_484
                value_485 = value_482
                if value_482:
                    value_486 = local_t2p_l4034_243144205d_351
                    value_487 = _Cell(value_486)
                    _roots.operands[-1].append(value_487)
                    value_488 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserAttrib_cc2fb11adb(state, value_487)
                    value_489 = _roots.keep(not (value_488))
                    value_485 = value_489
                if value_485:
                    with _roots.heap.statement_context:
                        value_490 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_490)
                        value_491 = _Cell(value_490)
                        _roots.operands[-1].append(value_491)
                        value_492 = _Cell("InvalidCharacterError")
                        _roots.operands[-1].append(value_492)
                        value_493 = local_t2p_l4026_e2bfe6575d_19
                        value_494 = value_493 + "'"
                        value_495 = local_t2p_l4034_243144205d_351
                        value_496 = value_494 + value_495
                        value_497 = value_496 + "' is not a valid attribute name."
                        value_498 = _Cell(value_497)
                        _roots.operands[-1].append(value_498)
                        value_499 = fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_491, value_492, value_498)
                        _roots.operands[-1].append(value_499)
                        raise _Thrown("_exception_37f69ecb266d05", value_499, True)
                else:
                    pass
            with _roots.heap.statement_context:
                value_500 = local_t2p_l4020_efd975959a_0.get()
                _roots.operands[-1].append(value_500)
                if value_500 is None:
                    raise PortableFault(1, None)
                value_501 = value_500.get()
                _roots.operands[-1].append(value_501)
                value_502 = (value_501._fields[0].get() if value_501._addressed & (1 << 0) else value_501._fields[0])
                _roots.operands[-1].append(value_502)
                value_503 = _Cell(value_502)
                _roots.operands[-1].append(value_503)
                value_504 = local_t2p_l4025_1d416618bb_13
                value_505 = _Cell(value_504)
                _roots.operands[-1].append(value_505)
                value_506 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_503, value_505)
                _roots.operands[-1].append(value_506)
                local_t2p_l4038_ef8d4a3a99_506 = _roots.bind(_Cell(value_506))
            with _roots.heap.statement_context:
                value_508 = local_t2p_l4038_ef8d4a3a99_506.get()
                _roots.operands[-1].append(value_508)
                if value_508 is None:
                    raise PortableFault(1, None)
                value_509 = value_508.get()
                _roots.operands[-1].append(value_509)
                value_510 = (value_509._fields[3].get() if value_509._addressed & (1 << 3) else value_509._fields[3])
                value_511 = value_510 == "http://www.w3.org/1999/xhtml"
                if value_511:
                    value_513 = local_t2p_l4034_243144205d_351
                    value_514 = _Cell(value_513)
                    _roots.operands[-1].append(value_514)
                    value_515 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_514)
                    value_512 = value_515
                else:
                    value_516 = local_t2p_l4034_243144205d_351
                    value_512 = value_516
                local_t2p_l4039_d88dae1636_516 = value_512
            with _roots.heap.statement_context:
                value_518 = local_t2p_l4024_f129c921a3_4.get()
                value_519 = value_518 == "setAttribute"
                if value_519:
                    with _roots.heap.statement_context:
                        value_520 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_520)
                        if value_520 is None:
                            raise PortableFault(1, None)
                        value_521 = value_520.get()
                        _roots.operands[-1].append(value_521)
                        value_522 = (value_521._fields[0].get() if value_521._addressed & (1 << 0) else value_521._fields[0])
                        _roots.operands[-1].append(value_522)
                        value_523 = _Cell(value_522)
                        _roots.operands[-1].append(value_523)
                        value_524 = local_t2p_l4025_1d416618bb_13
                        value_525 = _Cell(value_524)
                        _roots.operands[-1].append(value_525)
                        value_526 = local_t2p_l4039_d88dae1636_516
                        value_527 = _Cell(value_526)
                        _roots.operands[-1].append(value_527)
                        value_528 = local_t2p_l4036_88f0d5de92_457
                        value_529 = _Cell(value_528)
                        _roots.operands[-1].append(value_529)
                        value_530 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_523, value_525, value_527, value_529)
                    with _roots.heap.statement_context:
                        value_531 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_531)
                        raise _Return(value_531)
                else:
                    pass
            with _roots.heap.statement_context:
                value_532 = local_t2p_l4024_f129c921a3_4.get()
                value_533 = value_532 == "removeAttribute"
                if value_533:
                    with _roots.heap.statement_context:
                        value_534 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_534)
                        if value_534 is None:
                            raise PortableFault(1, None)
                        value_535 = value_534.get()
                        _roots.operands[-1].append(value_535)
                        value_536 = (value_535._fields[0].get() if value_535._addressed & (1 << 0) else value_535._fields[0])
                        _roots.operands[-1].append(value_536)
                        value_537 = _Cell(value_536)
                        _roots.operands[-1].append(value_537)
                        value_538 = local_t2p_l4025_1d416618bb_13
                        value_539 = _Cell(value_538)
                        _roots.operands[-1].append(value_539)
                        value_540 = local_t2p_l4039_d88dae1636_516
                        value_541 = _Cell(value_540)
                        _roots.operands[-1].append(value_541)
                        value_542 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomRemoveAttrib_6759f16e67(state, value_537, value_539, value_541)
                    with _roots.heap.statement_context:
                        value_543 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_543)
                        raise _Return(value_543)
                else:
                    pass
            with _roots.heap.statement_context:
                value_544 = local_t2p_l4024_f129c921a3_4.get()
                value_545 = value_544 == "toggleAttribute"
                if value_545:
                    with _roots.heap.statement_context:
                        value_546 = local_t2p_l4020_efd975959a_0.get()
                        _roots.operands[-1].append(value_546)
                        if value_546 is None:
                            raise PortableFault(1, None)
                        value_547 = value_546.get()
                        _roots.operands[-1].append(value_547)
                        value_548 = (value_547._fields[0].get() if value_547._addressed & (1 << 0) else value_547._fields[0])
                        _roots.operands[-1].append(value_548)
                        value_549 = _Cell(value_548)
                        _roots.operands[-1].append(value_549)
                        value_550 = local_t2p_l4025_1d416618bb_13
                        value_551 = _Cell(value_550)
                        _roots.operands[-1].append(value_551)
                        value_552 = local_t2p_l4039_d88dae1636_516
                        value_553 = _Cell(value_552)
                        _roots.operands[-1].append(value_553)
                        value_554 = local_t2p_l4037_228cf01aed_478
                        value_555 = _Cell(value_554)
                        _roots.operands[-1].append(value_555)
                        value_556 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomToggleAttrib_c4a84d53d9(state, value_549, value_551, value_553, value_555)
                        value_557 = _Cell(value_556)
                        _roots.operands[-1].append(value_557)
                        value_558 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_557)
                        _roots.operands[-1].append(value_558)
                        raise _Return(value_558)
                else:
                    pass
            with _roots.heap.statement_context:
                value_559 = local_t2p_l4020_efd975959a_0.get()
                _roots.operands[-1].append(value_559)
                if value_559 is None:
                    raise PortableFault(1, None)
                value_560 = value_559.get()
                _roots.operands[-1].append(value_560)
                value_561 = (value_560._fields[0].get() if value_560._addressed & (1 << 0) else value_560._fields[0])
                _roots.operands[-1].append(value_561)
                value_562 = _Cell(value_561)
                _roots.operands[-1].append(value_562)
                value_563 = local_t2p_l4025_1d416618bb_13
                value_564 = _Cell(value_563)
                _roots.operands[-1].append(value_564)
                value_565 = local_t2p_l4039_d88dae1636_516
                value_566 = _Cell(value_565)
                _roots.operands[-1].append(value_566)
                value_567 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_562, value_564, value_566)
                _roots.operands[-1].append(value_567)
                local_t2p_l4040_4a9909cdee_567 = _roots.bind(_Cell(value_567))
            with _roots.heap.statement_context:
                value_569 = local_t2p_l4024_f129c921a3_4.get()
                value_570 = value_569 == "hasAttribute"
                if value_570:
                    value_572 = local_t2p_l4040_4a9909cdee_567.get()
                    _roots.operands[-1].append(value_572)
                    value_573 = _storage._read_tag_37f69ecb266d05(value_572, _roots.operands[-1])
                    value_574 = value_573 != 1
                    value_575 = _Cell(value_574)
                    _roots.operands[-1].append(value_575)
                    value_576 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_575)
                    _roots.operands[-1].append(value_576)
                    value_571 = value_576
                else:
                    value_577 = local_t2p_l4040_4a9909cdee_567.get()
                    _roots.operands[-1].append(value_577)
                    value_578 = _storage._copy_37f69ecb266d05(value_577, False)
                    _roots.operands[-1].append(value_578)
                    value_571 = value_578
                raise _Return(value_571)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_setter_12790____3f2d205f92 = False
def fn_t2p_rt_browser_dom_ts_setter_12790____3f2d205f92(state, local_t2p_l4041_0ab93b487e_0, local_t2p_l4042_2cf130ce05_1, local_t2p_l4043_2984959a69_2, local_t2p_l4044_0da2cf608d_3, local_t2p_l4045_5e409b4d41_4):
    "Generated function: fn_t2p_rt_browser_dom_ts_setter_12790____3f2d205f92"
    global _linked_fn_t2p_rt_browser_dom_ts_setter_12790____3f2d205f92, unit_73e301235121, unit_8bbb157562b1, unit_aae94d9c4648, unit_bc6bfd611a40, unit_d4a918f8e741
    if not _linked_fn_t2p_rt_browser_dom_ts_setter_12790____3f2d205f92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_tree_7ab48553a9 as unit_aae94d9c4648
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_webidl_fd9430b3c6 as unit_d4a918f8e741
        _linked_fn_t2p_rt_browser_dom_ts_setter_12790____3f2d205f92 = True
    with state._heap.frame(state, (local_t2p_l4041_0ab93b487e_0, local_t2p_l4042_2cf130ce05_1, local_t2p_l4043_2984959a69_2, local_t2p_l4044_0da2cf608d_3, local_t2p_l4045_5e409b4d41_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4041_0ab93b487e_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4042_2cf130ce05_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4044_0da2cf608d_3.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_browser_dom_ts_jsBrowserDomIndex__e19c16dca0(state, value_7, value_10, value_12)
                local_t2p_l4046_0a56d88530_13 = value_13
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4044_0da2cf608d_3.get()
                value_16 = value_15 == "Node"
                value_17 = value_16
                if value_16:
                    value_18 = local_t2p_l4045_5e409b4d41_4.get()
                    value_19 = value_18 == "textContent"
                    value_20 = value_19
                    if not value_19:
                        value_21 = local_t2p_l4045_5e409b4d41_4.get()
                        value_22 = value_21 == "nodeValue"
                        value_20 = value_22
                    value_17 = value_20
                value_23 = value_17
                if not value_17:
                    value_24 = local_t2p_l4044_0da2cf608d_3.get()
                    value_25 = value_24 == "CharacterData"
                    value_26 = value_25
                    if value_25:
                        value_27 = local_t2p_l4045_5e409b4d41_4.get()
                        value_28 = value_27 == "data"
                        value_26 = value_28
                    value_23 = value_26
                if value_23:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_29 = local_t2p_l4043_2984959a69_2.get()
                            _roots.operands[-1].append(value_29)
                            if value_29 is None:
                                raise PortableFault(1, None)
                            value_30 = value_29.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _roots.keep(len(value_30.cells))
                            value_32 = int(value_31) & ((1 << 64) - 1)
                            value_33 = float(value_32)
                            value_34 = value_33 == 0.0
                            if value_34:
                                with _roots.heap.statement_context:
                                    value_35 = _Cell("t2p: directly calling this DOM setter without an argument needs its original protocol")
                                    _roots.operands[-1].append(value_35)
                                    value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_35)
                                    _roots.operands[-1].append(value_36)
                                    _roots.operands[0].append(value_36)
                                    return value_36
                            else:
                                pass
                        try:
                            value_37 = local_t2p_l4043_2984959a69_2.get()
                            if value_37 is None:
                                raise PortableFault(1, None)
                            value_38 = value_37.get()
                            value_39 = 0.0
                            if math.isnan(value_39):
                                value_39 = 0
                            elif math.isinf(value_39):
                                value_39 = ((1 << 64) - 1) if value_39 > 0 else 0
                            else:
                                value_39 = int(value_39)
                            value_40 = int(value_39) & ((1 << 64) - 1)
                            if value_40 < 0 or value_40 >= len(value_38.cells):
                                raise PortableFault(1, None)
                            value_41 = value_38.cells[value_40].get()
                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                            local_t2p_l4047_ae12ab8645_42 = _roots.bind(_Cell(value_42))
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l4044_0da2cf608d_3.get()
                            value_45 = value_44 == "Node"
                            value_46 = value_45
                            if value_45:
                                value_47 = local_t2p_l4047_ae12ab8645_42.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = _storage._read_tag_37f69ecb266d05(value_47, _roots.operands[-1])
                                value_49 = value_48 == 1
                                value_50 = value_49
                                if not value_49:
                                    value_51 = local_t2p_l4047_ae12ab8645_42.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._read_tag_37f69ecb266d05(value_51, _roots.operands[-1])
                                    value_53 = value_52 == 0
                                    value_50 = value_53
                                value_46 = value_50
                            if value_46:
                                value_54 = ""
                            else:
                                value_55 = local_t2p_l4047_ae12ab8645_42.get()
                                _roots.operands[-1].append(value_55)
                                value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                _roots.operands[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _roots.operands[-1].append(value_57)
                                value_58 = local_t2p_l4045_5e409b4d41_4.get()
                                value_59 = "Failed to set the '" + value_58
                                value_60 = value_59 + "' property on '"
                                value_61 = local_t2p_l4044_0da2cf608d_3.get()
                                value_62 = value_60 + value_61
                                value_63 = value_62 + "': "
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_57, value_64)
                                value_54 = value_65
                            local_t2p_l4048_38dac2b284_65 = value_54
                        with _roots.heap.statement_context:
                            value_67 = local_t2p_l4045_5e409b4d41_4.get()
                            value_68 = value_67 == "textContent"
                            if value_68:
                                with _roots.heap.statement_context:
                                    value_69 = local_t2p_l4041_0ab93b487e_0.get()
                                    _roots.operands[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _roots.operands[-1].append(value_70)
                                    value_71 = (value_70._fields[0].get() if value_70._addressed & (1 << 0) else value_70._fields[0])
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = local_t2p_l4046_0a56d88530_13
                                    value_74 = _Cell(value_73)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = local_t2p_l4048_38dac2b284_65
                                    value_76 = _Cell(value_75)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetTextContent_1_f2b9336138(state, value_72, value_74, value_76)
                            else:
                                with _roots.heap.statement_context:
                                    value_78 = local_t2p_l4041_0ab93b487e_0.get()
                                    _roots.operands[-1].append(value_78)
                                    if value_78 is None:
                                        raise PortableFault(1, None)
                                    value_79 = value_78.get()
                                    _roots.operands[-1].append(value_79)
                                    value_80 = (value_79._fields[0].get() if value_79._addressed & (1 << 0) else value_79._fields[0])
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = local_t2p_l4046_0a56d88530_13
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = local_t2p_l4048_38dac2b284_65
                                    value_85 = _Cell(value_84)
                                    _roots.operands[-1].append(value_85)
                                    value_86 = unit_aae94d9c4648.fn_t2p_rt_dom_tree_ts_jsDomSetNodeValue_245_90da31a512(state, value_81, value_83, value_85)
                        with _roots.heap.statement_context:
                            value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_87)
                            _roots.operands[0].append(value_87)
                            return value_87
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l4044_0da2cf608d_3.get()
                value_89 = value_88 == "Element"
                value_90 = value_89
                if value_89:
                    value_91 = local_t2p_l4045_5e409b4d41_4.get()
                    value_92 = value_91 == "id"
                    value_90 = value_92
                if value_90:
                    with _roots.heap.statement_context:
                        value_93 = local_t2p_l4043_2984959a69_2.get()
                        _roots.operands[-1].append(value_93)
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = _roots.keep(len(value_94.cells))
                        value_96 = int(value_95) & ((1 << 64) - 1)
                        value_97 = float(value_96)
                        value_98 = value_97 == 0.0
                        if value_98:
                            with _roots.heap.statement_context:
                                value_99 = _Cell("t2p: directly calling this DOM setter without an argument needs its original protocol")
                                _roots.operands[-1].append(value_99)
                                value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_99)
                                _roots.operands[-1].append(value_100)
                                _roots.operands[0].append(value_100)
                                return value_100
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_101 = local_t2p_l4043_2984959a69_2.get()
                        _roots.operands[-1].append(value_101)
                        if value_101 is None:
                            raise PortableFault(1, None)
                        value_102 = value_101.get()
                        _roots.operands[-1].append(value_102)
                        value_103 = _roots.keep(0.0)
                        if math.isnan(value_103):
                            value_103 = 0
                        elif math.isinf(value_103):
                            value_103 = ((1 << 64) - 1) if value_103 > 0 else 0
                        else:
                            value_103 = int(value_103)
                        value_104 = int(value_103) & ((1 << 64) - 1)
                        if value_104 < 0 or value_104 >= len(value_102.cells):
                            raise PortableFault(1, None)
                        value_105 = value_102.cells[value_104].get()
                        _roots.operands[-1].append(value_105)
                        value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                        _roots.operands[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _roots.operands[-1].append(value_107)
                        value_108 = _Cell("Failed to set the 'id' property on 'Element': ")
                        _roots.operands[-1].append(value_108)
                        value_109 = unit_d4a918f8e741.fn_t2p_rt_browser_webidl_ts_jsBrowserDomStr_0e7928ee90(state, value_107, value_108)
                        local_t2p_l4049_aa483124f8_109 = value_109
                    with _roots.heap.statement_context:
                        value_111 = local_t2p_l4041_0ab93b487e_0.get()
                        _roots.operands[-1].append(value_111)
                        if value_111 is None:
                            raise PortableFault(1, None)
                        value_112 = value_111.get()
                        _roots.operands[-1].append(value_112)
                        value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = local_t2p_l4046_0a56d88530_13
                        value_116 = _Cell(value_115)
                        _roots.operands[-1].append(value_116)
                        value_117 = _Cell("id")
                        _roots.operands[-1].append(value_117)
                        value_118 = local_t2p_l4049_aa483124f8_109
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        value_120 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomSetAttribute_7af417470d(state, value_114, value_116, value_117, value_119)
                    with _roots.heap.statement_context:
                        value_121 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_121)
                        _roots.operands[0].append(value_121)
                        return value_121
                else:
                    pass
            with _roots.heap.statement_context:
                value_122 = local_t2p_l4044_0da2cf608d_3.get()
                value_123 = "t2p: original DOM setter is not admitted: " + value_122
                value_124 = value_123 + "."
                value_125 = local_t2p_l4045_5e409b4d41_4.get()
                value_126 = value_124 + value_125
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_127)
                _roots.operands[-1].append(value_128)
                _roots.operands[0].append(value_128)
                return value_128
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb = False
def fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb(state, local_t2p_l4050_2d7bb8fdf4_0, local_t2p_l4051_1589f9db69_1):
    "Generated function: fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb"
    global _linked_fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb = True
    with state._heap.frame(state, (local_t2p_l4050_2d7bb8fdf4_0, local_t2p_l4051_1589f9db69_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4050_2d7bb8fdf4_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4050_2d7bb8fdf4_0.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[1].get() if value_8._addressed & (1 << 1) else value_8._fields[1])
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4050_2d7bb8fdf4_0.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(True)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l4051_1589f9db69_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_rt_browser_dom_ts_t2p_static_fn_1405_920fbfdcc9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = value_20.clone() if value_20 is not None else None
                        value_22 = _Cell(value_21)
                        return value_19(value_22)
                    return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1405_920fbfdcc9, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1405_920fbfdcc9), (state, capture0,))
                value_23 = _roots.keep(value_19(value_18))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_10, value_14, value_15, value_16, value_24)
                _roots.operands[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa = False
def fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa(state, local_t2p_l4052_00f392922b_0, local_t2p_l4053_615b41ef54_1, local_t2p_l4054_4b1d3f9e9f_2, local_t2p_l4055_c0e4825ffe_3) -> None:
    "Generated function: fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa"
    global _linked_fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa, unit_3e8550d7330a, unit_8bbb157562b1, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa = True
    with state._heap.frame(state, (local_t2p_l4052_00f392922b_0, local_t2p_l4053_615b41ef54_1, local_t2p_l4054_4b1d3f9e9f_2, local_t2p_l4055_c0e4825ffe_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4054_4b1d3f9e9f_2.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domProper_16a45798fc(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l4056_12623a10cc_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l4057_35ee98e49d_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l4057_35ee98e49d_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l4058_cfe44d823d_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4059_9db3ad12ef_13 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l4059_9db3ad12ef_13
                            value_16 = local_t2p_l4056_12623a10cc_7.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            _roots.heap.poll()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_23 = local_t2p_l4056_12623a10cc_7.get()
                                    if value_23 is None:
                                        raise PortableFault(1, None)
                                    value_24 = value_23.get()
                                    value_25 = local_t2p_l4059_9db3ad12ef_13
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
                                    local_t2p_l4060_46f81bb8cd_28 = _roots.bind(_Cell(value_28))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_30 = local_t2p_l4060_46f81bb8cd_28.get()
                                            _roots.operands[-1].append(value_30)
                                            if value_30 is None:
                                                raise PortableFault(1, None)
                                            value_31 = value_30.get()
                                            _roots.operands[-1].append(value_31)
                                            value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                            if value_32:
                                                value_34 = local_t2p_l4060_46f81bb8cd_28.get()
                                                _roots.operands[-1].append(value_34)
                                                if value_34 is None:
                                                    raise PortableFault(1, None)
                                                value_35 = value_34.get()
                                                _roots.operands[-1].append(value_35)
                                                value_36 = (value_35._fields[0].get() if value_35._addressed & (1 << 0) else value_35._fields[0])
                                                value_37 = _Cell(value_36)
                                                _roots.operands[-1].append(value_37)
                                                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsWellKnownSymbol_91684___9ae7393505(state, value_37)
                                                _roots.operands[-1].append(value_38)
                                                value_33 = value_38
                                            else:
                                                value_39 = local_t2p_l4060_46f81bb8cd_28.get()
                                                _roots.operands[-1].append(value_39)
                                                if value_39 is None:
                                                    raise PortableFault(1, None)
                                                value_40 = value_39.get()
                                                _roots.operands[-1].append(value_40)
                                                value_41 = (value_40._fields[0].get() if value_40._addressed & (1 << 0) else value_40._fields[0])
                                                value_42 = _Cell(value_41)
                                                _roots.operands[-1].append(value_42)
                                                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_42)
                                                _roots.operands[-1].append(value_43)
                                                value_33 = value_43
                                            value_44 = local_t2p_l4060_46f81bb8cd_28.get()
                                            _roots.operands[-1].append(value_44)
                                            if value_44 is None:
                                                raise PortableFault(1, None)
                                            value_45 = value_44.get()
                                            _roots.operands[-1].append(value_45)
                                            value_46 = (value_45._fields[7].get() if value_45._addressed & (1 << 7) else value_45._fields[7])
                                            _roots.operands[-1].append(value_46)
                                            value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                            _roots.operands[-1].append(value_47)
                                            value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_48)
                                            value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                            _roots.operands[-1].append(value_49)
                                            value_50 = local_t2p_l4060_46f81bb8cd_28.get()
                                            _roots.operands[-1].append(value_50)
                                            if value_50 is None:
                                                raise PortableFault(1, None)
                                            value_51 = value_50.get()
                                            _roots.operands[-1].append(value_51)
                                            value_52 = (value_51._fields[5].get() if value_51._addressed & (1 << 5) else value_51._fields[5])
                                            value_53 = local_t2p_l4060_46f81bb8cd_28.get()
                                            _roots.operands[-1].append(value_53)
                                            if value_53 is None:
                                                raise PortableFault(1, None)
                                            value_54 = value_53.get()
                                            _roots.operands[-1].append(value_54)
                                            value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                            value_56 = local_t2p_l4060_46f81bb8cd_28.get()
                                            _roots.operands[-1].append(value_56)
                                            if value_56 is None:
                                                raise PortableFault(1, None)
                                            value_57 = value_56.get()
                                            _roots.operands[-1].append(value_57)
                                            value_58 = (value_57._fields[3].get() if value_57._addressed & (1 << 3) else value_57._fields[3])
                                            value_59 = local_t2p_l4060_46f81bb8cd_28.get()
                                            _roots.operands[-1].append(value_59)
                                            if value_59 is None:
                                                raise PortableFault(1, None)
                                            value_60 = value_59.get()
                                            _roots.operands[-1].append(value_60)
                                            value_61 = (value_60._fields[4].get() if value_60._addressed & (1 << 4) else value_60._fields[4])
                                            value_62 = local_t2p_l4060_46f81bb8cd_28.get()
                                            _roots.operands[-1].append(value_62)
                                            if value_62 is None:
                                                raise PortableFault(1, None)
                                            value_63 = value_62.get()
                                            _roots.operands[-1].append(value_63)
                                            value_64 = (value_63._fields[6].get() if value_63._addressed & (1 << 6) else value_63._fields[6])
                                            if value_64:
                                                value_65 = ""
                                            else:
                                                value_66 = local_t2p_l4054_4b1d3f9e9f_2.get()
                                                value_67 = value_66 + "."
                                                value_68 = local_t2p_l4060_46f81bb8cd_28.get()
                                                _roots.operands[-1].append(value_68)
                                                if value_68 is None:
                                                    raise PortableFault(1, None)
                                                value_69 = value_68.get()
                                                _roots.operands[-1].append(value_69)
                                                value_70 = (value_69._fields[0].get() if value_69._addressed & (1 << 0) else value_69._fields[0])
                                                value_71 = value_67 + value_70
                                                value_65 = value_71
                                            value_72 = _roots.keep(unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Property_3144____a80919f1a4(value_33, value_47, value_48, value_49, value_52, value_55, value_58, value_61, value_65))
                                            local_t2p_l4061_953f86cb60_72 = _roots.bind(_Cell(value_72))
                                        value_74 = _roots.keep(local_t2p_l4061_953f86cb60_72)
                                        value_75 = _roots.keep(value_74)
                                    local_t2p_l4062_39dff84051_75 = _roots.bind(_Cell(value_75))
                                with _roots.heap.statement_context:
                                    value_77 = local_t2p_l4060_46f81bb8cd_28.get()
                                    _roots.operands[-1].append(value_77)
                                    if value_77 is None:
                                        raise PortableFault(1, None)
                                    value_78 = value_77.get()
                                    _roots.operands[-1].append(value_78)
                                    value_79 = (value_78._fields[0].get() if value_78._addressed & (1 << 0) else value_78._fields[0])
                                    value_80 = value_79 == "constructor"
                                    value_81 = value_80
                                    if value_80:
                                        value_82 = local_t2p_l4060_46f81bb8cd_28.get()
                                        _roots.operands[-1].append(value_82)
                                        if value_82 is None:
                                            raise PortableFault(1, None)
                                        value_83 = value_82.get()
                                        _roots.operands[-1].append(value_83)
                                        value_84 = (value_83._fields[5].get() if value_83._addressed & (1 << 5) else value_83._fields[5])
                                        value_85 = _roots.keep(not (value_84))
                                        value_81 = value_85
                                    if value_81:
                                        def value_86():
                                            nonlocal local_t2p_l4059_9db3ad12ef_13
                                            with _roots.heap.statement_context:
                                                value_87 = _roots.keep(None)
                                                try:
                                                    value_89 = local_t2p_l4062_39dff84051_75.get()
                                                    _roots.operands[-1].append(value_89)
                                                    if value_89 is None:
                                                        raise PortableFault(1, None)
                                                    value_90 = value_89.get()
                                                    _roots.operands[-1].append(value_90)
                                                    value_88 = value_90
                                                except PortableFault as value_91:
                                                    value_87 = value_91
                                                    value_88 = None
                                                value_92 = local_t2p_l4052_00f392922b_0.get()
                                                _roots.operands[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _roots.operands[-1].append(value_93)
                                                value_94 = local_t2p_l4055_c0e4825ffe_3.get()
                                                value_95 = _Cell(value_94)
                                                _roots.operands[-1].append(value_95)
                                                value_96 = _Cell(False)
                                                _roots.operands[-1].append(value_96)
                                                value_97 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_93, value_95, value_96)
                                                _roots.operands[-1].append(value_97)
                                                if value_87 is not None:
                                                    raise value_87
                                                value_88._cell(1).value = _storage._store_37f69ecb266d05(value_88._cell(1).value, value_97)
                                            try:
                                                value_98 = None
                                                try:
                                                    value_100 = local_t2p_l4062_39dff84051_75.get()
                                                    if value_100 is None:
                                                        raise PortableFault(1, None)
                                                    value_101 = value_100.get()
                                                    value_99 = value_101
                                                except PortableFault as value_102:
                                                    value_98 = value_102
                                                    value_99 = None
                                                if value_98 is not None:
                                                    raise value_98
                                                value_99._cell(8).value = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_86()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_103 = local_t2p_l4060_46f81bb8cd_28.get()
                                    _roots.operands[-1].append(value_103)
                                    if value_103 is None:
                                        raise PortableFault(1, None)
                                    value_104 = value_103.get()
                                    _roots.operands[-1].append(value_104)
                                    value_105 = (value_104._fields[0].get() if value_104._addressed & (1 << 0) else value_104._fields[0])
                                    value_106 = value_105 == "prototype"
                                    value_107 = value_106
                                    if value_106:
                                        value_108 = local_t2p_l4060_46f81bb8cd_28.get()
                                        _roots.operands[-1].append(value_108)
                                        if value_108 is None:
                                            raise PortableFault(1, None)
                                        value_109 = value_108.get()
                                        _roots.operands[-1].append(value_109)
                                        value_110 = (value_109._fields[5].get() if value_109._addressed & (1 << 5) else value_109._fields[5])
                                        value_111 = _roots.keep(not (value_110))
                                        value_107 = value_111
                                    if value_107:
                                        def value_112():
                                            nonlocal local_t2p_l4059_9db3ad12ef_13
                                            with _roots.heap.statement_context:
                                                value_113 = _roots.keep(None)
                                                try:
                                                    value_115 = local_t2p_l4062_39dff84051_75.get()
                                                    _roots.operands[-1].append(value_115)
                                                    if value_115 is None:
                                                        raise PortableFault(1, None)
                                                    value_116 = value_115.get()
                                                    _roots.operands[-1].append(value_116)
                                                    value_114 = value_116
                                                except PortableFault as value_117:
                                                    value_113 = value_117
                                                    value_114 = None
                                                value_118 = local_t2p_l4052_00f392922b_0.get()
                                                _roots.operands[-1].append(value_118)
                                                value_119 = _Cell(value_118)
                                                _roots.operands[-1].append(value_119)
                                                value_120 = local_t2p_l4055_c0e4825ffe_3.get()
                                                value_121 = _Cell(value_120)
                                                _roots.operands[-1].append(value_121)
                                                value_122 = _Cell(True)
                                                _roots.operands[-1].append(value_122)
                                                value_123 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_119, value_121, value_122)
                                                _roots.operands[-1].append(value_123)
                                                if value_113 is not None:
                                                    raise value_113
                                                value_114._cell(1).value = _storage._store_37f69ecb266d05(value_114._cell(1).value, value_123)
                                            try:
                                                value_124 = None
                                                try:
                                                    value_126 = local_t2p_l4062_39dff84051_75.get()
                                                    if value_126 is None:
                                                        raise PortableFault(1, None)
                                                    value_127 = value_126.get()
                                                    value_125 = value_127
                                                except PortableFault as value_128:
                                                    value_124 = value_128
                                                    value_125 = None
                                                if value_124 is not None:
                                                    raise value_124
                                                value_125._cell(8).value = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_112()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_129 = local_t2p_l4060_46f81bb8cd_28.get()
                                    _roots.operands[-1].append(value_129)
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129.get()
                                    _roots.operands[-1].append(value_130)
                                    value_131 = (value_130._fields[5].get() if value_130._addressed & (1 << 5) else value_130._fields[5])
                                    value_132 = value_131
                                    if value_131:
                                        value_133 = local_t2p_l4055_c0e4825ffe_3.get()
                                        value_134 = _Cell(value_133)
                                        _roots.operands[-1].append(value_134)
                                        value_135 = local_t2p_l4060_46f81bb8cd_28.get()
                                        _roots.operands[-1].append(value_135)
                                        if value_135 is None:
                                            raise PortableFault(1, None)
                                        value_136 = value_135.get()
                                        _roots.operands[-1].append(value_136)
                                        value_137 = (value_136._fields[0].get() if value_136._addressed & (1 << 0) else value_136._fields[0])
                                        value_138 = _Cell(value_137)
                                        _roots.operands[-1].append(value_138)
                                        value_139 = fn_t2p_rt_browser_dom_ts_gettable_6544____9be99cb330(state, value_134, value_138)
                                        value_132 = value_139
                                    if value_132:
                                        def value_140():
                                            nonlocal local_t2p_l4059_9db3ad12ef_13
                                            try:
                                                value_141 = local_t2p_l4060_46f81bb8cd_28.get()
                                                if value_141 is None:
                                                    raise PortableFault(1, None)
                                                value_142 = value_141.get()
                                                value_143 = (value_142._fields[0].get() if value_142._addressed & (1 << 0) else value_142._fields[0])
                                                local_t2p_l4063_58c8096e68_143 = value_143
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_145 = _roots.keep(None)
                                                try:
                                                    value_147 = local_t2p_l4062_39dff84051_75.get()
                                                    _roots.operands[-1].append(value_147)
                                                    if value_147 is None:
                                                        raise PortableFault(1, None)
                                                    value_148 = value_147.get()
                                                    _roots.operands[-1].append(value_148)
                                                    value_146 = value_148
                                                except PortableFault as value_149:
                                                    value_145 = value_149
                                                    value_146 = None
                                                value_150 = local_t2p_l4060_46f81bb8cd_28.get()
                                                _roots.operands[-1].append(value_150)
                                                if value_150 is None:
                                                    raise PortableFault(1, None)
                                                value_151 = value_150.get()
                                                _roots.operands[-1].append(value_151)
                                                value_152 = (value_151._fields[9].get() if value_151._addressed & (1 << 9) else value_151._fields[9])
                                                _roots.operands[-1].append(value_152)
                                                value_153 = _Cell(value_152)
                                                _roots.operands[-1].append(value_153)
                                                value_154 = local_t2p_l4052_00f392922b_0.get()
                                                _roots.operands[-1].append(value_154)
                                                value_155 = _Cell(value_154)
                                                _roots.operands[-1].append(value_155)
                                                value_156 = local_t2p_l4055_c0e4825ffe_3.get()
                                                value_157 = _Cell(value_156)
                                                _roots.operands[-1].append(value_157)
                                                value_158 = local_t2p_l4063_58c8096e68_143
                                                value_159 = _Cell(value_158)
                                                _roots.operands[-1].append(value_159)
                                                def value_160(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4):
                                                        return fn_t2p_rt_browser_dom_ts_t2p_static_fn_1494_d81f27cf23(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_161 = capture0.get()
                                                        value_162 = _Cell(value_161)
                                                        value_163 = capture1.get()
                                                        value_164 = _Cell(value_163)
                                                        value_165 = capture2.get()
                                                        value_166 = _Cell(value_165)
                                                        return value_160(value_162, value_164, value_166)
                                                    return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1494_d81f27cf23, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1494_d81f27cf23), (state, capture0, capture1, capture2,))
                                                value_167 = _roots.keep(value_160(value_155, value_157, value_159))
                                                value_168 = _Cell(value_167)
                                                _roots.operands[-1].append(value_168)
                                                value_169 = fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb(state, value_153, value_168)
                                                _roots.operands[-1].append(value_169)
                                                if value_145 is not None:
                                                    raise value_145
                                                value_146._cell(2).value = _storage._store_37f69ecb266d05(value_146._cell(2).value, value_169)
                                            with _roots.heap.statement_context:
                                                value_170 = local_t2p_l4060_46f81bb8cd_28.get()
                                                _roots.operands[-1].append(value_170)
                                                if value_170 is None:
                                                    raise PortableFault(1, None)
                                                value_171 = value_170.get()
                                                _roots.operands[-1].append(value_171)
                                                value_172 = (value_171._fields[10].get() if value_171._addressed & (1 << 10) else value_171._fields[10])
                                                _roots.operands[-1].append(value_172)
                                                if value_172 is None:
                                                    raise PortableFault(1, None)
                                                value_173 = value_172.get()
                                                _roots.operands[-1].append(value_173)
                                                value_174 = (value_173._fields[4].get() if value_173._addressed & (1 << 4) else value_173._fields[4])
                                                value_175 = value_174 >= 0.0
                                                if value_175:
                                                    with _roots.heap.statement_context:
                                                        value_176 = _roots.keep(None)
                                                        try:
                                                            value_178 = local_t2p_l4062_39dff84051_75.get()
                                                            _roots.operands[-1].append(value_178)
                                                            if value_178 is None:
                                                                raise PortableFault(1, None)
                                                            value_179 = value_178.get()
                                                            _roots.operands[-1].append(value_179)
                                                            value_177 = value_179
                                                        except PortableFault as value_180:
                                                            value_176 = value_180
                                                            value_177 = None
                                                        value_181 = local_t2p_l4060_46f81bb8cd_28.get()
                                                        _roots.operands[-1].append(value_181)
                                                        if value_181 is None:
                                                            raise PortableFault(1, None)
                                                        value_182 = value_181.get()
                                                        _roots.operands[-1].append(value_182)
                                                        value_183 = (value_182._fields[10].get() if value_182._addressed & (1 << 10) else value_182._fields[10])
                                                        _roots.operands[-1].append(value_183)
                                                        value_184 = _Cell(value_183)
                                                        _roots.operands[-1].append(value_184)
                                                        value_185 = local_t2p_l4052_00f392922b_0.get()
                                                        _roots.operands[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _roots.operands[-1].append(value_186)
                                                        value_187 = local_t2p_l4055_c0e4825ffe_3.get()
                                                        value_188 = _Cell(value_187)
                                                        _roots.operands[-1].append(value_188)
                                                        value_189 = local_t2p_l4063_58c8096e68_143
                                                        value_190 = _Cell(value_189)
                                                        _roots.operands[-1].append(value_190)
                                                        def value_191(capture0, capture1, capture2):
                                                            def invoke(argument3, argument4):
                                                                return fn_t2p_rt_browser_dom_ts_t2p_static_fn_1507_4bce02a40b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_192 = capture0.get()
                                                                value_193 = _Cell(value_192)
                                                                value_194 = capture1.get()
                                                                value_195 = _Cell(value_194)
                                                                value_196 = capture2.get()
                                                                value_197 = _Cell(value_196)
                                                                return value_191(value_193, value_195, value_197)
                                                            return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1507_4bce02a40b, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1507_4bce02a40b), (state, capture0, capture1, capture2,))
                                                        value_198 = _roots.keep(value_191(value_186, value_188, value_190))
                                                        value_199 = _Cell(value_198)
                                                        _roots.operands[-1].append(value_199)
                                                        value_200 = fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb(state, value_184, value_199)
                                                        _roots.operands[-1].append(value_200)
                                                        if value_176 is not None:
                                                            raise value_176
                                                        value_177._cell(3).value = _storage._store_37f69ecb266d05(value_177._cell(3).value, value_200)
                                                else:
                                                    pass
                                            try:
                                                value_201 = None
                                                try:
                                                    value_203 = local_t2p_l4062_39dff84051_75.get()
                                                    if value_203 is None:
                                                        raise PortableFault(1, None)
                                                    value_204 = value_203.get()
                                                    value_202 = value_204
                                                except PortableFault as value_205:
                                                    value_201 = value_205
                                                    value_202 = None
                                                if value_201 is not None:
                                                    raise value_201
                                                value_202._cell(8).value = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_140()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_206 = local_t2p_l4060_46f81bb8cd_28.get()
                                    _roots.operands[-1].append(value_206)
                                    if value_206 is None:
                                        raise PortableFault(1, None)
                                    value_207 = value_206.get()
                                    _roots.operands[-1].append(value_207)
                                    value_208 = (value_207._fields[5].get() if value_207._addressed & (1 << 5) else value_207._fields[5])
                                    value_209 = _roots.keep(not (value_208))
                                    value_210 = value_209
                                    if value_209:
                                        value_211 = local_t2p_l4060_46f81bb8cd_28.get()
                                        _roots.operands[-1].append(value_211)
                                        if value_211 is None:
                                            raise PortableFault(1, None)
                                        value_212 = value_211.get()
                                        _roots.operands[-1].append(value_212)
                                        value_213 = (value_212._fields[8].get() if value_212._addressed & (1 << 8) else value_212._fields[8])
                                        _roots.operands[-1].append(value_213)
                                        if value_213 is None:
                                            raise PortableFault(1, None)
                                        value_214 = value_213.get()
                                        _roots.operands[-1].append(value_214)
                                        value_215 = (value_214._fields[4].get() if value_214._addressed & (1 << 4) else value_214._fields[4])
                                        value_216 = value_215 >= 0.0
                                        value_210 = value_216
                                    value_217 = value_210
                                    if value_210:
                                        value_218 = local_t2p_l4055_c0e4825ffe_3.get()
                                        value_219 = _Cell(value_218)
                                        _roots.operands[-1].append(value_219)
                                        value_220 = local_t2p_l4060_46f81bb8cd_28.get()
                                        _roots.operands[-1].append(value_220)
                                        if value_220 is None:
                                            raise PortableFault(1, None)
                                        value_221 = value_220.get()
                                        _roots.operands[-1].append(value_221)
                                        value_222 = (value_221._fields[0].get() if value_221._addressed & (1 << 0) else value_221._fields[0])
                                        value_223 = _Cell(value_222)
                                        _roots.operands[-1].append(value_223)
                                        value_224 = fn_t2p_rt_browser_dom_ts_methodKnown_7203___9bd468e59b(state, value_219, value_223)
                                        value_217 = value_224
                                    if value_217:
                                        def value_225():
                                            nonlocal local_t2p_l4059_9db3ad12ef_13
                                            try:
                                                value_226 = local_t2p_l4060_46f81bb8cd_28.get()
                                                if value_226 is None:
                                                    raise PortableFault(1, None)
                                                value_227 = value_226.get()
                                                value_228 = (value_227._fields[0].get() if value_227._addressed & (1 << 0) else value_227._fields[0])
                                                local_t2p_l4064_890c9803ea_228 = value_228
                                            finally:
                                                _roots.heap.poll()
                                            with _roots.heap.statement_context:
                                                value_230 = _roots.keep(None)
                                                try:
                                                    value_232 = local_t2p_l4062_39dff84051_75.get()
                                                    _roots.operands[-1].append(value_232)
                                                    if value_232 is None:
                                                        raise PortableFault(1, None)
                                                    value_233 = value_232.get()
                                                    _roots.operands[-1].append(value_233)
                                                    value_231 = value_233
                                                except PortableFault as value_234:
                                                    value_230 = value_234
                                                    value_231 = None
                                                value_235 = local_t2p_l4060_46f81bb8cd_28.get()
                                                _roots.operands[-1].append(value_235)
                                                if value_235 is None:
                                                    raise PortableFault(1, None)
                                                value_236 = value_235.get()
                                                _roots.operands[-1].append(value_236)
                                                value_237 = (value_236._fields[8].get() if value_236._addressed & (1 << 8) else value_236._fields[8])
                                                _roots.operands[-1].append(value_237)
                                                value_238 = _Cell(value_237)
                                                _roots.operands[-1].append(value_238)
                                                value_239 = local_t2p_l4052_00f392922b_0.get()
                                                _roots.operands[-1].append(value_239)
                                                value_240 = _Cell(value_239)
                                                _roots.operands[-1].append(value_240)
                                                value_241 = local_t2p_l4055_c0e4825ffe_3.get()
                                                value_242 = _Cell(value_241)
                                                _roots.operands[-1].append(value_242)
                                                value_243 = local_t2p_l4064_890c9803ea_228
                                                value_244 = _Cell(value_243)
                                                _roots.operands[-1].append(value_244)
                                                def value_245(capture0, capture1, capture2):
                                                    def invoke(argument3, argument4):
                                                        return fn_t2p_rt_browser_dom_ts_t2p_static_fn_1529_2f2d8f2d96(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                                                    def clone():
                                                        value_246 = capture0.get()
                                                        value_247 = _Cell(value_246)
                                                        value_248 = capture1.get()
                                                        value_249 = _Cell(value_248)
                                                        value_250 = capture2.get()
                                                        value_251 = _Cell(value_250)
                                                        return value_245(value_247, value_249, value_251)
                                                    return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1529_2f2d8f2d96, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1529_2f2d8f2d96), (state, capture0, capture1, capture2,))
                                                value_252 = _roots.keep(value_245(value_240, value_242, value_244))
                                                value_253 = _Cell(value_252)
                                                _roots.operands[-1].append(value_253)
                                                value_254 = fn_t2p_rt_browser_dom_ts_callable_13888____b18facffcb(state, value_238, value_253)
                                                _roots.operands[-1].append(value_254)
                                                if value_230 is not None:
                                                    raise value_230
                                                value_231._cell(1).value = _storage._store_37f69ecb266d05(value_231._cell(1).value, value_254)
                                            try:
                                                value_255 = None
                                                try:
                                                    value_257 = local_t2p_l4062_39dff84051_75.get()
                                                    if value_257 is None:
                                                        raise PortableFault(1, None)
                                                    value_258 = value_257.get()
                                                    value_256 = value_258
                                                except PortableFault as value_259:
                                                    value_255 = value_259
                                                    value_256 = None
                                                if value_255 is not None:
                                                    raise value_255
                                                value_256._cell(8).value = ""
                                            finally:
                                                _roots.heap.poll()
                                        value_225()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_260 = local_t2p_l4058_cfe44d823d_12.get()
                                    _roots.operands[-1].append(value_260)
                                    if value_260 is None:
                                        raise PortableFault(1, None)
                                    value_261 = value_260.get()
                                    _roots.operands[-1].append(value_261)
                                    value_262 = local_t2p_l4062_39dff84051_75.get()
                                    _roots.operands[-1].append(value_262)
                                    value_263 = _roots.keep(value_261.capacity)
                                    try:
                                        value_261.cells.append(_Cell(value_262))
                                        value_264 = _roots.keep(len(value_261.cells))
                                        value_261.capacity = value_263 if value_264 <= value_263 else max(value_264, max(1, value_263 * 2))
                                        if value_261.capacity != value_263:
                                            value_261.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_265 = local_t2p_l4059_9db3ad12ef_13
                                value_266 = value_265 + 1.0
                                local_t2p_l4059_9db3ad12ef_13 = value_266
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_267 = local_t2p_l4053_615b41ef54_1.get()
                _roots.operands[-1].append(value_267)
                value_268 = _storage._copy_37f69ecb266d05(value_267, False)
                _roots.operands[-1].append(value_268)
                value_269 = _Cell(value_268)
                _roots.operands[-1].append(value_269)
                value_270 = fn_t2p_rt_browser_dom_ts_object_1690____e39642591a(state, value_269)
                _roots.operands[-1].append(value_270)
                value_271 = _Cell(value_270)
                _roots.operands[-1].append(value_271)
                value_272 = local_t2p_l4058_cfe44d823d_12.get()
                _roots.operands[-1].append(value_272)
                value_273 = _Cell(value_272)
                _roots.operands[-1].append(value_273)
                value_274 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsReplaceProperties_2872__fa3a8c5aeb(state, value_271, value_273)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_15469_d06315422d = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDom_15469_d06315422d(state, local_t2p_l4065_f99ebb45b4_0):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDom_15469_d06315422d"
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_15469_d06315422d, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_15469_d06315422d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDom_15469_d06315422d = True
    with state._heap.frame(state, (local_t2p_l4065_f99ebb45b4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4065_f99ebb45b4_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7(state, local_t2p_l4066_0900b02570_0, local_t2p_l4067_3b73f62dc8_1):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7"
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7, unit_232313f05355, unit_3d0c4d3b503e, unit_3e8550d7330a, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_bc6bfd611a40, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomWithEv_c674e49ed7 = True
    with state._heap.frame(state, (local_t2p_l4066_0900b02570_0, local_t2p_l4067_3b73f62dc8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domClassN_9fb53dd410(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l4068_ea3e576ffe_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l4069_acbfb57b1f_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l4069_acbfb57b1f_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l4070_40d2ace36c_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_10 = _Vector([], 0)
                        local_t2p_l4071_2377af97a7_10 = _roots.bind(_Cell(value_10))
                    finally:
                        _roots.heap.poll()
                    value_12 = _roots.keep(local_t2p_l4071_2377af97a7_10)
                    value_13 = _roots.keep(value_12)
                local_t2p_l4072_bce473fbbd_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l4073_a82ea8eb1b_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l4073_a82ea8eb1b_15)
                    value_18 = _roots.keep(value_17)
                local_t2p_l4074_2aca6689d0_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_20 = _Vector([], 0)
                        local_t2p_l4075_9be48961d8_20 = _roots.bind(_Cell(value_20))
                    finally:
                        _roots.heap.poll()
                    value_22 = _roots.keep(local_t2p_l4075_9be48961d8_20)
                    value_23 = _roots.keep(value_22)
                local_t2p_l4076_f7066646a1_23 = _roots.bind(_Cell(value_23))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l4066_0900b02570_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomDocument_135_e85d85dc34(state, value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l4068_ea3e576ffe_3.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l4070_40d2ace36c_8.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = local_t2p_l4072_bce473fbbd_13.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l4074_2aca6689d0_18.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l4076_f7066646a1_23.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_34)
                        value_35 = _roots.keep(Type_t2p_rt_browser_dom_ts_JsBrowserDom_1288__e00cf1a28a(value_28, value_29, value_30, value_31, value_32, value_33, value_34))
                        local_t2p_l4077_db1cb06279_35 = _roots.bind(_Cell(value_35))
                    value_37 = _roots.keep(local_t2p_l4077_db1cb06279_35)
                    value_38 = _roots.keep(value_37)
                local_t2p_l4078_90c3bebfb9_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4079_6e5bc323ff_39 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_41 = local_t2p_l4079_6e5bc323ff_39
                            value_42 = local_t2p_l4068_ea3e576ffe_3.get()
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            value_44 = len(value_43.cells)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            value_46 = float(value_45)
                            value_47 = value_41 < value_46
                            value_48 = value_47
                        finally:
                            _roots.heap.poll()
                        if not value_48:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_49 = local_t2p_l4068_ea3e576ffe_3.get()
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = local_t2p_l4079_6e5bc323ff_39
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
                                    local_t2p_l4080_8e3b0506d0_54 = value_54
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_56 = local_t2p_l4080_8e3b0506d0_54
                                    value_57 = _Cell(value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_fcdef3aaaa(state, value_57)
                                    _roots.operands[-1].append(value_58)
                                    local_t2p_l4081_8fae281898_58 = _roots.bind(_Cell(value_58))
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l4080_8e3b0506d0_54
                                    value_61 = value_60 == "EventTarget"
                                    value_62 = value_61
                                    if value_61:
                                        value_63 = local_t2p_l4067_3b73f62dc8_1.get()
                                        _roots.operands[-1].append(value_63)
                                        value_64 = _storage._read_tag_37f69ecb266d05(value_63, _roots.operands[-1])
                                        value_65 = value_64 != 0
                                        value_62 = value_65
                                    if value_62:
                                        def value_66():
                                            nonlocal local_t2p_l4079_6e5bc323ff_39, local_t2p_l4080_8e3b0506d0_54
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_67 = local_t2p_l4067_3b73f62dc8_1.get()
                                                    _roots.operands[-1].append(value_67)
                                                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                                    _roots.operands[-1].append(value_68)
                                                    value_69 = _Cell(value_68)
                                                    _roots.operands[-1].append(value_69)
                                                    value_70 = _Cell("prototype")
                                                    _roots.operands[-1].append(value_70)
                                                    value_71 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_69, value_70)
                                                    _roots.operands[-1].append(value_71)
                                                    local_t2p_l4082_a6c7bd623f_71 = _roots.bind(_Cell(value_71))
                                                with _roots.heap.statement_context:
                                                    value_73 = local_t2p_l4067_3b73f62dc8_1.get()
                                                    _roots.operands[-1].append(value_73)
                                                    value_74 = _storage._read_tag_37f69ecb266d05(value_73, _roots.operands[-1])
                                                    value_75 = value_74 != 6
                                                    value_76 = value_75
                                                    if not value_75:
                                                        value_77 = local_t2p_l4082_a6c7bd623f_71.get()
                                                        _roots.operands[-1].append(value_77)
                                                        value_78 = _storage._read_tag_37f69ecb266d05(value_77, _roots.operands[-1])
                                                        value_79 = value_78 != 6
                                                        value_76 = value_79
                                                    if value_76:
                                                        with _roots.heap.statement_context:
                                                            value_80 = _Cell("t2p: browser EventTarget root requires its original object identity")
                                                            _roots.operands[-1].append(value_80)
                                                            value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_80)
                                                            _roots.operands[-1].append(value_81)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_82 = local_t2p_l4070_40d2ace36c_8.get()
                                                    _roots.operands[-1].append(value_82)
                                                    if value_82 is None:
                                                        raise PortableFault(1, None)
                                                    value_83 = value_82.get()
                                                    _roots.operands[-1].append(value_83)
                                                    value_84 = local_t2p_l4082_a6c7bd623f_71.get()
                                                    _roots.operands[-1].append(value_84)
                                                    value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                                                    _roots.operands[-1].append(value_85)
                                                    value_86 = _roots.keep(value_83.capacity)
                                                    try:
                                                        value_83.cells.append(_Cell(value_85))
                                                        value_87 = _roots.keep(len(value_83.cells))
                                                        value_83.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                                                        if value_83.capacity != value_86:
                                                            value_83.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_88 = local_t2p_l4072_bce473fbbd_13.get()
                                                    _roots.operands[-1].append(value_88)
                                                    if value_88 is None:
                                                        raise PortableFault(1, None)
                                                    value_89 = value_88.get()
                                                    _roots.operands[-1].append(value_89)
                                                    value_90 = local_t2p_l4067_3b73f62dc8_1.get()
                                                    _roots.operands[-1].append(value_90)
                                                    value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                                                    _roots.operands[-1].append(value_91)
                                                    value_92 = _roots.keep(value_89.capacity)
                                                    try:
                                                        value_89.cells.append(_Cell(value_91))
                                                        value_93 = _roots.keep(len(value_89.cells))
                                                        value_89.capacity = value_92 if value_93 <= value_92 else max(value_93, max(1, value_92 * 2))
                                                        if value_89.capacity != value_92:
                                                            value_89.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    raise _Continue()
                                        value_66()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_94 = local_t2p_l4070_40d2ace36c_8.get()
                                    _roots.operands[-1].append(value_94)
                                    if value_94 is None:
                                        raise PortableFault(1, None)
                                    value_95 = value_94.get()
                                    _roots.operands[-1].append(value_95)
                                    value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                                    _roots.operands[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_97, value_99)
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_101)
                                    _roots.operands[-1].append(value_102)
                                    value_103 = _roots.keep(value_95.capacity)
                                    try:
                                        value_95.cells.append(_Cell(value_102))
                                        value_104 = _roots.keep(len(value_95.cells))
                                        value_95.capacity = value_103 if value_104 <= value_103 else max(value_104, max(1, value_103 * 2))
                                        if value_95.capacity != value_103:
                                            value_95.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                with _roots.heap.statement_context:
                                    value_105 = local_t2p_l4072_bce473fbbd_13.get()
                                    _roots.operands[-1].append(value_105)
                                    if value_105 is None:
                                        raise PortableFault(1, None)
                                    value_106 = value_105.get()
                                    _roots.operands[-1].append(value_106)
                                    value_107 = local_t2p_l4081_8fae281898_58.get()
                                    _roots.operands[-1].append(value_107)
                                    if value_107 is None:
                                        raise PortableFault(1, None)
                                    value_108 = value_107.get()
                                    _roots.operands[-1].append(value_108)
                                    value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                                    value_110 = _Cell(value_109)
                                    _roots.operands[-1].append(value_110)
                                    value_111 = local_t2p_l4081_8fae281898_58.get()
                                    _roots.operands[-1].append(value_111)
                                    if value_111 is None:
                                        raise PortableFault(1, None)
                                    value_112 = value_111.get()
                                    _roots.operands[-1].append(value_112)
                                    value_113 = (value_112._fields[1].get() if value_112._addressed & (1 << 1) else value_112._fields[1])
                                    value_114 = _Cell(value_113)
                                    _roots.operands[-1].append(value_114)
                                    value_115 = local_t2p_l4080_8e3b0506d0_54
                                    value_116 = _Cell(value_115)
                                    _roots.operands[-1].append(value_116)
                                    def value_117(capture0):
                                        def invoke(argument1, argument2):
                                            return fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a(state, capture0, _Cell(argument1), _Cell(argument2))
                                        def clone():
                                            value_118 = capture0.get()
                                            value_119 = _Cell(value_118)
                                            return value_117(value_119)
                                        return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a), (state, capture0,))
                                    value_120 = _roots.keep(value_117(value_116))
                                    value_121 = _Cell(value_120)
                                    _roots.operands[-1].append(value_121)
                                    value_122 = local_t2p_l4080_8e3b0506d0_54
                                    value_123 = _Cell(value_122)
                                    _roots.operands[-1].append(value_123)
                                    def value_124(capture0):
                                        def invoke(argument1, argument2):
                                            return fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588(state, capture0, _Cell(argument1), _Cell(argument2))
                                        def clone():
                                            value_125 = capture0.get()
                                            value_126 = _Cell(value_125)
                                            return value_124(value_126)
                                        return _Function(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588, invoke, clone, state._function_code(fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588), (state, capture0,))
                                    value_127 = _roots.keep(value_124(value_123))
                                    value_128 = _Cell(value_127)
                                    _roots.operands[-1].append(value_128)
                                    value_129 = local_t2p_l4081_8fae281898_58.get()
                                    _roots.operands[-1].append(value_129)
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129.get()
                                    _roots.operands[-1].append(value_130)
                                    value_131 = (value_130._fields[2].get() if value_130._addressed & (1 << 2) else value_130._fields[2])
                                    value_132 = _Cell(value_131)
                                    _roots.operands[-1].append(value_132)
                                    value_133 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceHostFunction_6786_204f735f8b(state, value_110, value_114, value_121, value_128, value_132)
                                    _roots.operands[-1].append(value_133)
                                    value_134 = _roots.keep(value_106.capacity)
                                    try:
                                        value_106.cells.append(_Cell(value_133))
                                        value_135 = _roots.keep(len(value_106.cells))
                                        value_106.capacity = value_134 if value_135 <= value_134 else max(value_135, max(1, value_134 * 2))
                                        if value_106.capacity != value_134:
                                            value_106.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_136 = local_t2p_l4079_6e5bc323ff_39
                                value_137 = value_136 + 1.0
                                local_t2p_l4079_6e5bc323ff_39 = value_137
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4083_183ff34114_137 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_139 = local_t2p_l4083_183ff34114_137
                            value_140 = local_t2p_l4068_ea3e576ffe_3.get()
                            if value_140 is None:
                                raise PortableFault(1, None)
                            value_141 = value_140.get()
                            value_142 = len(value_141.cells)
                            value_143 = int(value_142) & ((1 << 64) - 1)
                            value_144 = float(value_143)
                            value_145 = value_139 < value_144
                            value_146 = value_145
                        finally:
                            _roots.heap.poll()
                        if not value_146:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_147 = local_t2p_l4068_ea3e576ffe_3.get()
                                _roots.operands[-1].append(value_147)
                                if value_147 is None:
                                    raise PortableFault(1, None)
                                value_148 = value_147.get()
                                _roots.operands[-1].append(value_148)
                                value_149 = local_t2p_l4083_183ff34114_137
                                value_150 = _roots.keep(value_149)
                                if math.isnan(value_150):
                                    value_150 = 0
                                elif math.isinf(value_150):
                                    value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                else:
                                    value_150 = int(value_150)
                                value_151 = int(value_150) & ((1 << 64) - 1)
                                if value_151 < 0 or value_151 >= len(value_148.cells):
                                    raise PortableFault(1, None)
                                value_152 = value_148.cells[value_151].get()
                                value_153 = value_152 == "EventTarget"
                                value_154 = value_153
                                if value_153:
                                    value_155 = local_t2p_l4067_3b73f62dc8_1.get()
                                    _roots.operands[-1].append(value_155)
                                    value_156 = _storage._read_tag_37f69ecb266d05(value_155, _roots.operands[-1])
                                    value_157 = value_156 != 0
                                    value_154 = value_157
                                if value_154:
                                    with _roots.heap.statement_context:
                                        raise _Continue()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_158 = _roots.keep(None)
                                try:
                                    value_160 = local_t2p_l4070_40d2ace36c_8.get()
                                    _roots.operands[-1].append(value_160)
                                    if value_160 is None:
                                        raise PortableFault(1, None)
                                    value_161 = value_160.get()
                                    _roots.operands[-1].append(value_161)
                                    value_162 = local_t2p_l4083_183ff34114_137
                                    value_163 = _roots.keep(value_162)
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
                                    _roots.operands[-1].append(value_165)
                                    value_166 = _storage._copy_37f69ecb266d05(value_165, False)
                                    _roots.operands[-1].append(value_166)
                                    value_167 = _Cell(value_166)
                                    _roots.operands[-1].append(value_167)
                                    value_168 = fn_t2p_rt_browser_dom_ts_object_1690____e39642591a(state, value_167)
                                    _roots.operands[-1].append(value_168)
                                    if value_168 is None:
                                        raise PortableFault(1, None)
                                    value_169 = value_168.get()
                                    _roots.operands[-1].append(value_169)
                                    value_159 = value_169
                                except PortableFault as value_170:
                                    value_158 = value_170
                                    value_159 = None
                                value_171 = local_t2p_l4078_90c3bebfb9_38.get()
                                _roots.operands[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _roots.operands[-1].append(value_172)
                                value_173 = local_t2p_l4068_ea3e576ffe_3.get()
                                _roots.operands[-1].append(value_173)
                                if value_173 is None:
                                    raise PortableFault(1, None)
                                value_174 = value_173.get()
                                _roots.operands[-1].append(value_174)
                                value_175 = local_t2p_l4083_183ff34114_137
                                value_176 = _roots.keep(value_175)
                                if math.isnan(value_176):
                                    value_176 = 0
                                elif math.isinf(value_176):
                                    value_176 = ((1 << 64) - 1) if value_176 > 0 else 0
                                else:
                                    value_176 = int(value_176)
                                value_177 = int(value_176) & ((1 << 64) - 1)
                                if value_177 < 0 or value_177 >= len(value_174.cells):
                                    raise PortableFault(1, None)
                                value_178 = value_174.cells[value_177].get()
                                value_179 = value_178 + ".prototype"
                                value_180 = _Cell(value_179)
                                _roots.operands[-1].append(value_180)
                                value_181 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domParent_5550f6cb36(state, value_180)
                                value_182 = _Cell(value_181)
                                _roots.operands[-1].append(value_182)
                                value_183 = fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96(state, value_172, value_182)
                                _roots.operands[-1].append(value_183)
                                if value_158 is not None:
                                    raise value_158
                                value_159._cell(0).value = _storage._store_37f69ecb266d05(value_159._cell(0).value, value_183)
                            with _roots.heap.statement_context:
                                value_184 = _roots.keep(None)
                                try:
                                    value_186 = local_t2p_l4072_bce473fbbd_13.get()
                                    _roots.operands[-1].append(value_186)
                                    if value_186 is None:
                                        raise PortableFault(1, None)
                                    value_187 = value_186.get()
                                    _roots.operands[-1].append(value_187)
                                    value_188 = local_t2p_l4083_183ff34114_137
                                    value_189 = _roots.keep(value_188)
                                    if math.isnan(value_189):
                                        value_189 = 0
                                    elif math.isinf(value_189):
                                        value_189 = ((1 << 64) - 1) if value_189 > 0 else 0
                                    else:
                                        value_189 = int(value_189)
                                    value_190 = int(value_189) & ((1 << 64) - 1)
                                    if value_190 < 0 or value_190 >= len(value_187.cells):
                                        raise PortableFault(1, None)
                                    value_191 = value_187.cells[value_190].get()
                                    _roots.operands[-1].append(value_191)
                                    value_192 = _storage._copy_37f69ecb266d05(value_191, False)
                                    _roots.operands[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _roots.operands[-1].append(value_193)
                                    value_194 = fn_t2p_rt_browser_dom_ts_object_1690____e39642591a(state, value_193)
                                    _roots.operands[-1].append(value_194)
                                    if value_194 is None:
                                        raise PortableFault(1, None)
                                    value_195 = value_194.get()
                                    _roots.operands[-1].append(value_195)
                                    value_185 = value_195
                                except PortableFault as value_196:
                                    value_184 = value_196
                                    value_185 = None
                                value_197 = local_t2p_l4078_90c3bebfb9_38.get()
                                _roots.operands[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _roots.operands[-1].append(value_198)
                                value_199 = local_t2p_l4068_ea3e576ffe_3.get()
                                _roots.operands[-1].append(value_199)
                                if value_199 is None:
                                    raise PortableFault(1, None)
                                value_200 = value_199.get()
                                _roots.operands[-1].append(value_200)
                                value_201 = local_t2p_l4083_183ff34114_137
                                value_202 = _roots.keep(value_201)
                                if math.isnan(value_202):
                                    value_202 = 0
                                elif math.isinf(value_202):
                                    value_202 = ((1 << 64) - 1) if value_202 > 0 else 0
                                else:
                                    value_202 = int(value_202)
                                value_203 = int(value_202) & ((1 << 64) - 1)
                                if value_203 < 0 or value_203 >= len(value_200.cells):
                                    raise PortableFault(1, None)
                                value_204 = value_200.cells[value_203].get()
                                value_205 = value_204 + ".constructor"
                                value_206 = _Cell(value_205)
                                _roots.operands[-1].append(value_206)
                                value_207 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domParent_5550f6cb36(state, value_206)
                                value_208 = _Cell(value_207)
                                _roots.operands[-1].append(value_208)
                                value_209 = fn_t2p_rt_browser_dom_ts_parent_2145____a412801e96(state, value_198, value_208)
                                _roots.operands[-1].append(value_209)
                                if value_184 is not None:
                                    raise value_184
                                value_185._cell(0).value = _storage._store_37f69ecb266d05(value_185._cell(0).value, value_209)
                            with _roots.heap.statement_context:
                                value_210 = local_t2p_l4078_90c3bebfb9_38.get()
                                _roots.operands[-1].append(value_210)
                                value_211 = _Cell(value_210)
                                _roots.operands[-1].append(value_211)
                                value_212 = local_t2p_l4070_40d2ace36c_8.get()
                                _roots.operands[-1].append(value_212)
                                if value_212 is None:
                                    raise PortableFault(1, None)
                                value_213 = value_212.get()
                                _roots.operands[-1].append(value_213)
                                value_214 = local_t2p_l4083_183ff34114_137
                                value_215 = _roots.keep(value_214)
                                if math.isnan(value_215):
                                    value_215 = 0
                                elif math.isinf(value_215):
                                    value_215 = ((1 << 64) - 1) if value_215 > 0 else 0
                                else:
                                    value_215 = int(value_215)
                                value_216 = int(value_215) & ((1 << 64) - 1)
                                if value_216 < 0 or value_216 >= len(value_213.cells):
                                    raise PortableFault(1, None)
                                value_217 = value_213.cells[value_216].get()
                                _roots.operands[-1].append(value_217)
                                value_218 = _storage._copy_37f69ecb266d05(value_217, False)
                                _roots.operands[-1].append(value_218)
                                value_219 = _Cell(value_218)
                                _roots.operands[-1].append(value_219)
                                value_220 = local_t2p_l4068_ea3e576ffe_3.get()
                                _roots.operands[-1].append(value_220)
                                if value_220 is None:
                                    raise PortableFault(1, None)
                                value_221 = value_220.get()
                                _roots.operands[-1].append(value_221)
                                value_222 = local_t2p_l4083_183ff34114_137
                                value_223 = _roots.keep(value_222)
                                if math.isnan(value_223):
                                    value_223 = 0
                                elif math.isinf(value_223):
                                    value_223 = ((1 << 64) - 1) if value_223 > 0 else 0
                                else:
                                    value_223 = int(value_223)
                                value_224 = int(value_223) & ((1 << 64) - 1)
                                if value_224 < 0 or value_224 >= len(value_221.cells):
                                    raise PortableFault(1, None)
                                value_225 = value_221.cells[value_224].get()
                                value_226 = value_225 + ".prototype"
                                value_227 = _Cell(value_226)
                                _roots.operands[-1].append(value_227)
                                value_228 = local_t2p_l4068_ea3e576ffe_3.get()
                                _roots.operands[-1].append(value_228)
                                if value_228 is None:
                                    raise PortableFault(1, None)
                                value_229 = value_228.get()
                                _roots.operands[-1].append(value_229)
                                value_230 = local_t2p_l4083_183ff34114_137
                                value_231 = _roots.keep(value_230)
                                if math.isnan(value_231):
                                    value_231 = 0
                                elif math.isinf(value_231):
                                    value_231 = ((1 << 64) - 1) if value_231 > 0 else 0
                                else:
                                    value_231 = int(value_231)
                                value_232 = int(value_231) & ((1 << 64) - 1)
                                if value_232 < 0 or value_232 >= len(value_229.cells):
                                    raise PortableFault(1, None)
                                value_233 = value_229.cells[value_232].get()
                                value_234 = _Cell(value_233)
                                _roots.operands[-1].append(value_234)
                                value_235 = fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa(state, value_211, value_219, value_227, value_234)
                            with _roots.heap.statement_context:
                                value_236 = local_t2p_l4078_90c3bebfb9_38.get()
                                _roots.operands[-1].append(value_236)
                                value_237 = _Cell(value_236)
                                _roots.operands[-1].append(value_237)
                                value_238 = local_t2p_l4072_bce473fbbd_13.get()
                                _roots.operands[-1].append(value_238)
                                if value_238 is None:
                                    raise PortableFault(1, None)
                                value_239 = value_238.get()
                                _roots.operands[-1].append(value_239)
                                value_240 = local_t2p_l4083_183ff34114_137
                                value_241 = _roots.keep(value_240)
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
                                _roots.operands[-1].append(value_243)
                                value_244 = _storage._copy_37f69ecb266d05(value_243, False)
                                _roots.operands[-1].append(value_244)
                                value_245 = _Cell(value_244)
                                _roots.operands[-1].append(value_245)
                                value_246 = local_t2p_l4068_ea3e576ffe_3.get()
                                _roots.operands[-1].append(value_246)
                                if value_246 is None:
                                    raise PortableFault(1, None)
                                value_247 = value_246.get()
                                _roots.operands[-1].append(value_247)
                                value_248 = local_t2p_l4083_183ff34114_137
                                value_249 = _roots.keep(value_248)
                                if math.isnan(value_249):
                                    value_249 = 0
                                elif math.isinf(value_249):
                                    value_249 = ((1 << 64) - 1) if value_249 > 0 else 0
                                else:
                                    value_249 = int(value_249)
                                value_250 = int(value_249) & ((1 << 64) - 1)
                                if value_250 < 0 or value_250 >= len(value_247.cells):
                                    raise PortableFault(1, None)
                                value_251 = value_247.cells[value_250].get()
                                value_252 = value_251 + ".constructor"
                                value_253 = _Cell(value_252)
                                _roots.operands[-1].append(value_253)
                                value_254 = local_t2p_l4068_ea3e576ffe_3.get()
                                _roots.operands[-1].append(value_254)
                                if value_254 is None:
                                    raise PortableFault(1, None)
                                value_255 = value_254.get()
                                _roots.operands[-1].append(value_255)
                                value_256 = local_t2p_l4083_183ff34114_137
                                value_257 = _roots.keep(value_256)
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
                                _roots.operands[-1].append(value_260)
                                value_261 = fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa(state, value_237, value_245, value_253, value_260)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_262 = local_t2p_l4083_183ff34114_137
                                value_263 = value_262 + 1.0
                                local_t2p_l4083_183ff34114_137 = value_263
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_264 = local_t2p_l4078_90c3bebfb9_38.get()
                _roots.operands[0].append(value_264)
                return value_264
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_d66f9c72f0 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_d66f9c72f0(state, local_t2p_l4084_e120cd5edc_0, local_t2p_l4085_ac4baa924a_1) -> None:
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_d66f9c72f0"
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_d66f9c72f0, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_d66f9c72f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomAttach_d66f9c72f0 = True
    with state._heap.frame(state, (local_t2p_l4084_e120cd5edc_0, local_t2p_l4085_ac4baa924a_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4085_ac4baa924a_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 != 6
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l4085_ac4baa924a_1.get()
                    _roots.operands[-1].append(value_7)
                    if value_7.tag != 6:
                        raise PortableFault(1, None)
                    value_8 = value_7._read(0)
                    _roots.operands[-1].append(value_8)
                    if value_8 is None:
                        raise PortableFault(1, None)
                    value_9 = value_8.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = (value_9._fields[5].get() if value_9._addressed & (1 << 5) else value_9._fields[5])
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._copy_798546d244897c(value_10, False)
                    _roots.operands[-1].append(value_11)
                    value_12 = value_11.tag
                    value_13 = value_12 != 33
                    value_6 = value_13
                value_14 = value_6
                if not value_6:
                    value_15 = local_t2p_l4084_e120cd5edc_0.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = (value_16._fields[6].get() if value_16._addressed & (1 << 6) else value_16._fields[6])
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._read_tag_37f69ecb266d05(value_17, _roots.operands[-1])
                    value_19 = value_18 != 1
                    value_14 = value_19
                if value_14:
                    with _roots.heap.statement_context:
                        value_20 = _Cell("t2p: document view requires one original Window owner")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _roots.operands[-1].append(value_21)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_22 = None
                try:
                    value_24 = local_t2p_l4084_e120cd5edc_0.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_23 = value_25
                except PortableFault as value_26:
                    value_22 = value_26
                    value_23 = None
                value_27 = local_t2p_l4085_ac4baa924a_1.get()
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                if value_22 is not None:
                    raise value_22
                value_23._cell(6).value = _storage._store_37f69ecb266d05(value_23._cell(6).value, value_28)
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, local_t2p_l4086_c47bb3c511_0, local_t2p_l4087_a7fe9473eb_1, local_t2p_l4088_a4545e8072_2):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db"
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db, unit_232313f05355, unit_73e301235121, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db = True
    with state._heap.frame(state, (local_t2p_l4086_c47bb3c511_0, local_t2p_l4087_a7fe9473eb_1, local_t2p_l4088_a4545e8072_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4087_a7fe9473eb_1.get()
                value_5 = value_4 != "Error"
                value_6 = value_5
                if value_5:
                    value_7 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_8 = value_7 != "SyntaxError"
                    value_6 = value_8
                value_9 = value_6
                if value_6:
                    value_10 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_11 = value_10 != "InvalidCharacterError"
                    value_9 = value_11
                value_12 = value_9
                if value_9:
                    value_13 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_14 = value_13 != "NamespaceError"
                    value_12 = value_14
                value_15 = value_12
                if value_12:
                    value_16 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_17 = value_16 != "HierarchyRequestError"
                    value_15 = value_17
                value_18 = value_15
                if value_15:
                    value_19 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_20 = value_19 != "NotFoundError"
                    value_18 = value_20
                value_21 = value_18
                if value_18:
                    value_22 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_23 = value_22 != "NotSupportedError"
                    value_21 = value_23
                value_24 = value_21
                if value_21:
                    value_25 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_26 = value_25 != "InvalidStateError"
                    value_24 = value_26
                value_27 = value_24
                if value_24:
                    value_28 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_29 = value_28 != "AbortError"
                    value_27 = value_29
                value_30 = value_27
                if value_27:
                    value_31 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_32 = value_31 != "DataCloneError"
                    value_30 = value_32
                value_33 = value_30
                if value_30:
                    value_34 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_35 = value_34 != "EncodingError"
                    value_33 = value_35
                if value_33:
                    with _roots.heap.statement_context:
                        value_36 = _Cell("t2p: DOMException code selection is not admitted")
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_36)
                        _roots.operands[-1].append(value_37)
                        _roots.operands[0].append(value_37)
                        return value_37
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l4087_a7fe9473eb_1.get()
                value_39 = value_38 == "SyntaxError"
                if value_39:
                    value_40 = 12.0
                else:
                    value_41 = local_t2p_l4087_a7fe9473eb_1.get()
                    value_42 = value_41 == "NamespaceError"
                    if value_42:
                        value_43 = 14.0
                    else:
                        value_44 = local_t2p_l4087_a7fe9473eb_1.get()
                        value_45 = value_44 == "InvalidCharacterError"
                        if value_45:
                            value_46 = 5.0
                        else:
                            value_47 = local_t2p_l4087_a7fe9473eb_1.get()
                            value_48 = value_47 == "HierarchyRequestError"
                            if value_48:
                                value_49 = 3.0
                            else:
                                value_50 = local_t2p_l4087_a7fe9473eb_1.get()
                                value_51 = value_50 == "NotFoundError"
                                if value_51:
                                    value_52 = 8.0
                                else:
                                    value_53 = local_t2p_l4087_a7fe9473eb_1.get()
                                    value_54 = value_53 == "NotSupportedError"
                                    if value_54:
                                        value_55 = 9.0
                                    else:
                                        value_56 = local_t2p_l4087_a7fe9473eb_1.get()
                                        value_57 = value_56 == "InvalidStateError"
                                        if value_57:
                                            value_58 = 11.0
                                        else:
                                            value_59 = local_t2p_l4087_a7fe9473eb_1.get()
                                            value_60 = value_59 == "AbortError"
                                            if value_60:
                                                value_61 = 20.0
                                            else:
                                                value_62 = local_t2p_l4087_a7fe9473eb_1.get()
                                                value_63 = value_62 == "DataCloneError"
                                                if value_63:
                                                    value_64 = 25.0
                                                else:
                                                    value_64 = 0.0
                                                value_61 = value_64
                                            value_58 = value_61
                                        value_55 = value_58
                                    value_52 = value_55
                                value_49 = value_52
                            value_46 = value_49
                        value_43 = value_46
                    value_40 = value_43
                local_t2p_l4089_ebfc9f3eb3_64 = value_40
            with _roots.heap.statement_context:
                value_66 = local_t2p_l4086_c47bb3c511_0.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell("DOMException")
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(True)
                _roots.operands[-1].append(value_69)
                value_70 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_67, value_68, value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(12, [])
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_71, value_73)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_75)
                _roots.operands[-1].append(value_76)
                local_t2p_l4090_9e939c7170_76 = _roots.bind(_Cell(value_76))
            with _roots.heap.statement_context:
                value_78 = local_t2p_l4086_c47bb3c511_0.get()
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l4090_9e939c7170_76.get()
                _roots.operands[-1].append(value_80)
                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell("DOMException.instance")
                _roots.operands[-1].append(value_83)
                value_84 = _Cell("DOMException")
                _roots.operands[-1].append(value_84)
                value_85 = fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa(state, value_79, value_82, value_83, value_84)
            with _roots.heap.statement_context:
                value_86 = local_t2p_l4086_c47bb3c511_0.get()
                _roots.operands[-1].append(value_86)
                if value_86 is None:
                    raise PortableFault(1, None)
                value_87 = value_86.get()
                _roots.operands[-1].append(value_87)
                value_88 = (value_87._fields[5].get() if value_87._addressed & (1 << 5) else value_87._fields[5])
                _roots.operands[-1].append(value_88)
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _roots.operands[-1].append(value_89)
                with _roots.heap.scope_context:
                    try:
                        value_90 = local_t2p_l4090_9e939c7170_76.get()
                        value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                        value_92 = local_t2p_l4087_a7fe9473eb_1.get()
                        value_93 = local_t2p_l4088_a4545e8072_2.get()
                        value_94 = local_t2p_l4089_ebfc9f3eb3_64
                        value_95 = Type_t2p_rt_browser_dom_ts_JsBrowserDomError__1073b85689(value_91, value_92, value_93, value_94)
                        local_t2p_l4091_d1dda45a9c_95 = _roots.bind(_Cell(value_95))
                    finally:
                        _roots.heap.poll()
                    value_97 = _roots.keep(local_t2p_l4091_d1dda45a9c_95)
                    value_98 = _roots.keep(value_97)
                value_99 = _roots.keep(value_89.capacity)
                try:
                    value_89.cells.append(_Cell(value_98))
                    value_100 = _roots.keep(len(value_89.cells))
                    value_89.capacity = value_99 if value_100 <= value_99 else max(value_100, max(1, value_99 * 2))
                    if value_89.capacity != value_99:
                        value_89.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_101 = local_t2p_l4090_9e939c7170_76.get()
                value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                _roots.operands[0].append(value_102)
                return value_102
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_nodeClass_18575____cc0123e841 = False
def fn_t2p_rt_browser_dom_ts_nodeClass_18575____cc0123e841(state, local_t2p_l4092_187b056738_0, local_t2p_l4093_716d0c82fd_1) -> str:
    "Generated function: fn_t2p_rt_browser_dom_ts_nodeClass_18575____cc0123e841"
    global _linked_fn_t2p_rt_browser_dom_ts_nodeClass_18575____cc0123e841, unit_3e8550d7330a, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_dom_ts_nodeClass_18575____cc0123e841:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_dom_ts_nodeClass_18575____cc0123e841 = True
    with state._heap.frame(state, (local_t2p_l4092_187b056738_0, local_t2p_l4093_716d0c82fd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4092_187b056738_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4093_716d0c82fd_1.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l4094_fe32f84f97_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = value_13 == "#document"
                if value_14:
                    try:
                        return "HTMLDocument"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
                value_18 = value_17 == "#documentType"
                if value_18:
                    try:
                        return "DocumentType"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_19)
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _roots.operands[-1].append(value_20)
                value_21 = (value_20._fields[1].get() if value_20._addressed & (1 << 1) else value_20._fields[1])
                value_22 = value_21 == "#document-fragment"
                if value_22:
                    try:
                        return "DocumentFragment"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_23 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = (value_24._fields[1].get() if value_24._addressed & (1 << 1) else value_24._fields[1])
                value_26 = value_25 == "#text"
                if value_26:
                    try:
                        return "Text"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_27 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = (value_28._fields[1].get() if value_28._addressed & (1 << 1) else value_28._fields[1])
                value_30 = value_29 == "#comment"
                if value_30:
                    try:
                        return "Comment"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_31 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = (value_32._fields[3].get() if value_32._addressed & (1 << 3) else value_32._fields[3])
                value_34 = value_33 == "http://www.w3.org/1999/xhtml"
                if value_34:
                    with _roots.heap.statement_context:
                        value_35 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = (value_36._fields[2].get() if value_36._addressed & (1 << 2) else value_36._fields[2])
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domHtmlIn_45f7a45680(state, value_38)
                        local_t2p_l4095_5bb7b32a6f_39 = value_39
                    with _roots.heap.statement_context:
                        value_41 = local_t2p_l4095_5bb7b32a6f_39
                        value_42 = value_41 != ""
                        if value_42:
                            try:
                                value_43 = local_t2p_l4095_5bb7b32a6f_39
                                return value_43
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                        value_47 = value_46 == "html"
                        if value_47:
                            try:
                                return "HTMLHtmlElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_48 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_48)
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = (value_49._fields[2].get() if value_49._addressed & (1 << 2) else value_49._fields[2])
                        value_51 = value_50 == "head"
                        if value_51:
                            try:
                                return "HTMLHeadElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_52)
                        if value_52 is None:
                            raise PortableFault(1, None)
                        value_53 = value_52.get()
                        _roots.operands[-1].append(value_53)
                        value_54 = (value_53._fields[2].get() if value_53._addressed & (1 << 2) else value_53._fields[2])
                        value_55 = value_54 == "body"
                        if value_55:
                            try:
                                return "HTMLBodyElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_56 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_56)
                        if value_56 is None:
                            raise PortableFault(1, None)
                        value_57 = value_56.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = (value_57._fields[2].get() if value_57._addressed & (1 << 2) else value_57._fields[2])
                        value_59 = value_58 == "div"
                        if value_59:
                            try:
                                return "HTMLDivElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_60)
                        if value_60 is None:
                            raise PortableFault(1, None)
                        value_61 = value_60.get()
                        _roots.operands[-1].append(value_61)
                        value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                        value_63 = value_62 == "span"
                        if value_63:
                            try:
                                return "HTMLSpanElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_64)
                        if value_64 is None:
                            raise PortableFault(1, None)
                        value_65 = value_64.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                        value_67 = value_66 == "title"
                        if value_67:
                            try:
                                return "HTMLTitleElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_68 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_68)
                        if value_68 is None:
                            raise PortableFault(1, None)
                        value_69 = value_68.get()
                        _roots.operands[-1].append(value_69)
                        value_70 = (value_69._fields[2].get() if value_69._addressed & (1 << 2) else value_69._fields[2])
                        value_71 = value_70 == "meta"
                        if value_71:
                            try:
                                return "HTMLMetaElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_72 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_72)
                        if value_72 is None:
                            raise PortableFault(1, None)
                        value_73 = value_72.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = (value_73._fields[2].get() if value_73._addressed & (1 << 2) else value_73._fields[2])
                        value_75 = value_74 == "link"
                        if value_75:
                            try:
                                return "HTMLLinkElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_76 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_76)
                        if value_76 is None:
                            raise PortableFault(1, None)
                        value_77 = value_76.get()
                        _roots.operands[-1].append(value_77)
                        value_78 = (value_77._fields[2].get() if value_77._addressed & (1 << 2) else value_77._fields[2])
                        value_79 = value_78 == "script"
                        if value_79:
                            try:
                                return "HTMLScriptElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_80 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_80)
                        if value_80 is None:
                            raise PortableFault(1, None)
                        value_81 = value_80.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = (value_81._fields[2].get() if value_81._addressed & (1 << 2) else value_81._fields[2])
                        value_83 = value_82 == "section"
                        if value_83:
                            try:
                                return "HTMLElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_84 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_84)
                        if value_84 is None:
                            raise PortableFault(1, None)
                        value_85 = value_84.get()
                        _roots.operands[-1].append(value_85)
                        value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                        value_87 = value_86 == "DIV"
                        if value_87:
                            try:
                                return "HTMLUnknownElement"
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_88)
                if value_88 is None:
                    raise PortableFault(1, None)
                value_89 = value_88.get()
                _roots.operands[-1].append(value_89)
                value_90 = (value_89._fields[3].get() if value_89._addressed & (1 << 3) else value_89._fields[3])
                value_91 = value_90 == "http://www.w3.org/2000/svg"
                if value_91:
                    with _roots.heap.statement_context:
                        value_92 = local_t2p_l4094_fe32f84f97_9.get()
                        _roots.operands[-1].append(value_92)
                        if value_92 is None:
                            raise PortableFault(1, None)
                        value_93 = value_92.get()
                        _roots.operands[-1].append(value_93)
                        value_94 = (value_93._fields[2].get() if value_93._addressed & (1 << 2) else value_93._fields[2])
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domSvgInt_cc9764a222(state, value_95)
                        local_t2p_l4096_d157624db5_96 = value_96
                    with _roots.heap.statement_context:
                        value_98 = local_t2p_l4096_d157624db5_96
                        value_99 = value_98 != ""
                        if value_99:
                            try:
                                value_100 = local_t2p_l4096_d157624db5_96
                                return value_100
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_101 = local_t2p_l4094_fe32f84f97_9.get()
                _roots.operands[-1].append(value_101)
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _roots.operands[-1].append(value_102)
                value_103 = (value_102._fields[3].get() if value_102._addressed & (1 << 3) else value_102._fields[3])
                value_104 = value_103 != "http://www.w3.org/1999/xhtml"
                value_105 = value_104
                if value_104:
                    value_106 = local_t2p_l4094_fe32f84f97_9.get()
                    _roots.operands[-1].append(value_106)
                    if value_106 is None:
                        raise PortableFault(1, None)
                    value_107 = value_106.get()
                    _roots.operands[-1].append(value_107)
                    value_108 = (value_107._fields[3].get() if value_107._addressed & (1 << 3) else value_107._fields[3])
                    value_109 = value_108 != "http://www.w3.org/2000/svg"
                    value_105 = value_109
                if value_105:
                    try:
                        return "Element"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = _Cell("t2p: this DOM element requires its original interface mapping")
                _roots.operands[-1].append(value_110)
                value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_110)
                _roots.operands[-1].append(value_111)
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25 = False
def fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25(state, local_t2p_l4097_4d134b9bbe_0, local_t2p_l4098_dcc7a6d101_1):
    "Generated function: fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25"
    global _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_bc6bfd611a40, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_dom_ts_jsBrowserDomNode_1_1db820ee25 = True
    with state._heap.frame(state, (local_t2p_l4097_4d134b9bbe_0, local_t2p_l4098_dcc7a6d101_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4098_dcc7a6d101_1.get()
                value_4 = value_3 < 0.0
                if value_4:
                    with _roots.heap.statement_context:
                        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_5)
                        _roots.operands[0].append(value_5)
                        return value_5
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4097_4d134b9bbe_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l4098_dcc7a6d101_1.get()
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_9, value_11)
                _roots.operands[-1].append(value_12)
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_13 = local_t2p_l4097_4d134b9bbe_0.get()
                        if value_13 is None:
                            raise PortableFault(1, None)
                        value_14 = value_13.get()
                        value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                        if value_15 is None:
                            raise PortableFault(1, None)
                        value_16 = value_15.get()
                        value_17 = len(value_16.cells)
                        value_18 = int(value_17) & ((1 << 64) - 1)
                        value_19 = float(value_18)
                        value_20 = local_t2p_l4098_dcc7a6d101_1.get()
                        value_21 = value_19 <= value_20
                        value_22 = value_21
                    finally:
                        _roots.heap.poll()
                    if not value_22:
                        break
                    try:
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l4097_4d134b9bbe_0.get()
                            _roots.operands[-1].append(value_23)
                            if value_23 is None:
                                raise PortableFault(1, None)
                            value_24 = value_23.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = (value_24._fields[4].get() if value_24._addressed & (1 << 4) else value_24._fields[4])
                            _roots.operands[-1].append(value_25)
                            if value_25 is None:
                                raise PortableFault(1, None)
                            value_26 = value_25.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                            _roots.operands[-1].append(value_27)
                            value_28 = _roots.keep(value_26.capacity)
                            try:
                                value_26.cells.append(_Cell(value_27))
                                value_29 = _roots.keep(len(value_26.cells))
                                value_26.capacity = value_28 if value_29 <= value_28 else max(value_29, max(1, value_28 * 2))
                                if value_26.capacity != value_28:
                                    value_26.owner = object()
                            except (MemoryError, OverflowError):
                                raise PortableFault(1, None)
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
                value_30 = local_t2p_l4097_4d134b9bbe_0.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[4].get() if value_31._addressed & (1 << 4) else value_31._fields[4])
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                value_34 = local_t2p_l4098_dcc7a6d101_1.get()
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
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                local_t2p_l4099_55d2254279_38 = _roots.bind(_Cell(value_38))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_40 = local_t2p_l4099_55d2254279_38.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._read_tag_37f69ecb266d05(value_40, _roots.operands[-1])
                value_42 = value_41 == 6
                if value_42:
                    try:
                        value_43 = local_t2p_l4099_55d2254279_38.get()
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        _roots.operands[0].append(value_44)
                        return value_44
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_45 = local_t2p_l4097_4d134b9bbe_0.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l4097_4d134b9bbe_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l4098_dcc7a6d101_1.get()
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = fn_t2p_rt_browser_dom_ts_nodeClass_18575____cc0123e841(state, value_48, value_50)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(True)
                _roots.operands[-1].append(value_53)
                value_54 = fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_46, value_52, value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(35, [])
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_55, value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_59)
                _roots.operands[-1].append(value_60)
                local_t2p_l4100_d643e3f5d9_60 = _roots.bind(_Cell(value_60))
            with _roots.heap.statement_context:
                value_62 = _roots.keep(None)
                try:
                    value_64 = local_t2p_l4100_d643e3f5d9_60.get()
                    _roots.operands[-1].append(value_64)
                    value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                    _roots.operands[-1].append(value_65)
                    value_66 = _Cell(value_65)
                    _roots.operands[-1].append(value_66)
                    value_67 = fn_t2p_rt_browser_dom_ts_object_1690____e39642591a(state, value_66)
                    _roots.operands[-1].append(value_67)
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    _roots.operands[-1].append(value_68)
                    value_63 = value_68
                except PortableFault as value_69:
                    value_62 = value_69
                    value_63 = None
                if value_62 is not None:
                    raise value_62
                value_63._cell(9).value = True
            with _roots.heap.statement_context:
                value_70 = local_t2p_l4098_dcc7a6d101_1.get()
                value_71 = value_70 == 0.0
                if value_71:
                    with _roots.heap.statement_context:
                        value_72 = local_t2p_l4097_4d134b9bbe_0.get()
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l4100_d643e3f5d9_60.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell("Document.instance")
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell("Document")
                        _roots.operands[-1].append(value_78)
                        value_79 = fn_t2p_rt_browser_dom_ts_install_14156____9da843c6aa(state, value_73, value_76, value_77, value_78)
                else:
                    pass
            try:
                value_80 = None
                try:
                    value_82 = local_t2p_l4097_4d134b9bbe_0.get()
                    if value_82 is None:
                        raise PortableFault(1, None)
                    value_83 = value_82.get()
                    value_84 = (value_83._fields[4].get() if value_83._addressed & (1 << 4) else value_83._fields[4])
                    if value_84 is None:
                        raise PortableFault(1, None)
                    value_85 = value_84.get()
                    value_81 = value_85
                except PortableFault as value_86:
                    value_80 = value_86
                    value_81 = None
                value_87 = local_t2p_l4098_dcc7a6d101_1.get()
                value_88 = value_87
                if math.isnan(value_88):
                    value_88 = 0
                elif math.isinf(value_88):
                    value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                else:
                    value_88 = int(value_88)
                value_89 = int(value_88) & ((1 << 64) - 1)
                value_90 = local_t2p_l4100_d643e3f5d9_60.get()
                value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                if value_80 is not None:
                    raise value_80
                if value_89 < 0 or value_89 >= len(value_81.cells):
                    raise PortableFault(1, None)
                value_81.cells[value_89].value = _storage._store_37f69ecb266d05(value_81.cells[value_89].value, value_91)
            finally:
                _roots.heap.poll()
            try:
                value_92 = local_t2p_l4100_d643e3f5d9_60.get()
                value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_1405_920fbfdcc9(state, local_t2p_l4101_1755b4e6e0_0, local_t2p_l4102_783f73f994_1, local_t2p_l4103_34a4e98ec9_2, local_t2p_l4104_e76c5591b1_3, local_t2p_l4105_1cdad312a3_4):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_1405_920fbfdcc9"
    with state._heap.frame(state, (local_t2p_l4101_1755b4e6e0_0, local_t2p_l4102_783f73f994_1, local_t2p_l4103_34a4e98ec9_2, local_t2p_l4104_e76c5591b1_3, local_t2p_l4105_1cdad312a3_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4101_1755b4e6e0_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4104_e76c5591b1_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l4105_1cdad312a3_4.get()
                _roots.operands[-1].append(value_9)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_10 = value_6.invoke(value_8, value_9)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_1494_d81f27cf23(state, local_t2p_l4106_b6111ee578_0, local_t2p_l4107_f3efcf7733_1, local_t2p_l4108_5a8e364a50_2, local_t2p_l4109_22995f6435_3, local_t2p_l4110_f551861b4f_4):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_1494_d81f27cf23"
    with state._heap.frame(state, (local_t2p_l4106_b6111ee578_0, local_t2p_l4107_f3efcf7733_1, local_t2p_l4108_5a8e364a50_2, local_t2p_l4109_22995f6435_3, local_t2p_l4110_f551861b4f_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4106_b6111ee578_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4109_22995f6435_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4107_f3efcf7733_1.get()
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4108_5a8e364a50_2.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_browser_dom_ts_getter_3373____9f3303c2fd(state, value_7, value_10, value_12, value_14)
                _roots.operands[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_1507_4bce02a40b(state, local_t2p_l4111_7483a19298_0, local_t2p_l4112_7305eacbac_1, local_t2p_l4113_f7281a916c_2, local_t2p_l4114_4c8fe9d139_3, local_t2p_l4115_3b35d9eb44_4):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_1507_4bce02a40b"
    with state._heap.frame(state, (local_t2p_l4111_7483a19298_0, local_t2p_l4112_7305eacbac_1, local_t2p_l4113_f7281a916c_2, local_t2p_l4114_4c8fe9d139_3, local_t2p_l4115_3b35d9eb44_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4111_7483a19298_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4114_4c8fe9d139_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4115_3b35d9eb44_4.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4112_7305eacbac_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l4113_f7281a916c_2.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_dom_ts_setter_12790____3f2d205f92(state, value_7, value_10, value_12, value_14, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_dom_ts_t2p_static_fn_1529_2f2d8f2d96(state, local_t2p_l4116_074f872b18_0, local_t2p_l4117_3188006b9f_1, local_t2p_l4118_82e8a6ae5a_2, local_t2p_l4119_433d2e3278_3, local_t2p_l4120_7a046de6a2_4):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_1529_2f2d8f2d96"
    with state._heap.frame(state, (local_t2p_l4116_074f872b18_0, local_t2p_l4117_3188006b9f_1, local_t2p_l4118_82e8a6ae5a_2, local_t2p_l4119_433d2e3278_3, local_t2p_l4120_7a046de6a2_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4116_074f872b18_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l4119_433d2e3278_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4120_7a046de6a2_4.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4117_3188006b9f_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l4118_82e8a6ae5a_2.get()
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_browser_dom_ts_method_8187____33ee5bde3d(state, value_7, value_10, value_12, value_14, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a = False
def fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a(state, local_t2p_l4121_d223039a50_0, local_t2p_l4122_5101f5d3d0_1, local_t2p_l4123_e08087cbf6_2):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a"
    global _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1662_6fc36d432a = True
    with state._heap.frame(state, (local_t2p_l4121_d223039a50_0, local_t2p_l4122_5101f5d3d0_1, local_t2p_l4123_e08087cbf6_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4121_d223039a50_0.get()
                value_5 = "t2p: original DOM constructor call needs its own protocol: " + value_4
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588 = False
def fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588(state, local_t2p_l4124_75a8497273_0, local_t2p_l4125_91372ee6be_1, local_t2p_l4126_930318b9f3_2):
    "Generated function: fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588"
    global _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588, unit_73e301235121
    if not _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_browser_dom_ts_t2p_static_fn_1674_ada2cff588 = True
    with state._heap.frame(state, (local_t2p_l4124_75a8497273_0, local_t2p_l4125_91372ee6be_1, local_t2p_l4126_930318b9f3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4124_75a8497273_0.get()
                value_5 = "t2p: original DOM construction needs its own protocol: " + value_4
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value
