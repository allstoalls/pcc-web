# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_animation_css_ts_ElementA_ac11f69e3f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356636313665363936643631373436393666366535663633373337333566373437335f73343536633635366436353665373434313665363936643631373436393666366537333566333533393339"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_selected_d7cbbb688b(self):
        return self._cell(1)

    @property
    def _slot_states_923b4b90ea(self):
        return self._cell(2)

class Type_t2p_rt_browser_animation_css_ts_JsCssAni_f7bf0a5967(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663632373236663737373336353732356636313665363936643631373436393666366535663633373337333566373437335f733461373334333733373334313665363936643631373436393666366537333566333733303332"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_program_1310ca2c89(self):
        return self._cell(1)

    @property
    def _slot_env_b77349bf1f(self):
        return self._cell(2)

    @property
    def _slot_elements_b0b17893a5(self):
        return self._cell(3)

    @property
    def _slot_validate_133c8eb86c(self):
        return self._cell(4)

def fn_t2p_rt_browser_animation_css_ts_element__8c64371d13(state, local_t2p_l7136_d2aa2beaf6_0, local_t2p_l7137_e72ec5f4c4_1):
    "Generated function: fn_t2p_rt_browser_animation_css_ts_element__8c64371d13"
    with state._heap.frame(state, (local_t2p_l7136_d2aa2beaf6_0, local_t2p_l7137_e72ec5f4c4_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7138_8732e0b34f_2 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_4 = local_t2p_l7138_8732e0b34f_2
                            value_5 = local_t2p_l7136_d2aa2beaf6_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[3].get() if value_6._addressed & (1 << 3) else value_6._fields[3])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_13:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l7136_d2aa2beaf6_0.get()
                                _stmt_stack[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _stmt_stack[-1].append(value_15)
                                value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = local_t2p_l7138_8732e0b34f_2
                                value_19 = value_18
                                if math.isnan(value_19):
                                    value_19 = 0
                                elif math.isinf(value_19):
                                    value_19 = ((1 << 64) - 1) if value_19 > 0 else 0
                                else:
                                    value_19 = int(value_19)
                                value_20 = int(value_19) & ((1 << 64) - 1)
                                if value_20 < 0 or value_20 >= len(value_17.cells):
                                    raise PortableFault(1, None)
                                value_21 = value_17.cells[value_20].get()
                                _stmt_stack[-1].append(value_21)
                                if value_21 is None:
                                    raise PortableFault(1, None)
                                value_22 = value_21.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                                value_24 = local_t2p_l7137_e72ec5f4c4_1.get()
                                value_25 = value_23 == value_24
                                if value_25:
                                    try:
                                        value_26 = local_t2p_l7136_d2aa2beaf6_0.get()
                                        if value_26 is None:
                                            raise PortableFault(1, None)
                                        value_27 = value_26.get()
                                        value_28 = (value_27._fields[3].get() if value_27._addressed & (1 << 3) else value_27._fields[3])
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = local_t2p_l7138_8732e0b34f_2
                                        value_31 = value_30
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
                                        _roots.operands[0].append(value_33)
                                        return value_33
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
                                value_34 = local_t2p_l7138_8732e0b34f_2
                                value_35 = value_34 + 1.0
                                local_t2p_l7138_8732e0b34f_2 = value_35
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
                        value_36 = local_t2p_l7137_e72ec5f4c4_1.get()
                        with _roots.heap.scope_context:
                            try:
                                value_37 = _Vector([], 0)
                                local_t2p_l7139_9dede0aacb_37 = _roots.bind(_Cell(value_37))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = _roots.keep(local_t2p_l7139_9dede0aacb_37)
                            value_40 = value_39
                        with _roots.heap.scope_context:
                            try:
                                value_41 = _Vector([], 0)
                                local_t2p_l7140_3d31041614_41 = _roots.bind(_Cell(value_41))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = _roots.keep(local_t2p_l7140_3d31041614_41)
                            value_44 = value_43
                        value_45 = _roots.keep(Type_t2p_rt_browser_animation_css_ts_ElementA_ac11f69e3f(value_36, value_40, value_44))
                        local_t2p_l7141_c1e15c783c_45 = _roots.bind(_Cell(value_45))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l7141_c1e15c783c_45)
                    value_48 = value_47
                local_t2p_l7142_647f47d9ed_48 = value_48
                _roots.scopes[-1].append(local_t2p_l7142_647f47d9ed_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l7136_d2aa2beaf6_0.get()
                _stmt_stack[-1].append(value_50)
                if value_50 is None:
                    raise PortableFault(1, None)
                value_51 = value_50.get()
                _stmt_stack[-1].append(value_51)
                value_52 = (value_51._fields[3].get() if value_51._addressed & (1 << 3) else value_51._fields[3])
                _stmt_stack[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7142_647f47d9ed_48
                value_55 = value_53.capacity
                try:
                    value_53.cells.append(_Cell(value_54))
                    value_56 = len(value_53.cells)
                    value_53.capacity = value_55 if value_56 <= value_55 else max(value_56, max(1, value_55 * 2))
                    if value_53.capacity != value_55:
                        value_53.owner = object()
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
                value_57 = local_t2p_l7142_647f47d9ed_48
                _roots.operands[0].append(value_57)
                return value_57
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

def fn_t2p_rt_browser_animation_css_ts_same_109_78b8d80ab1(state, local_t2p_l7143_1adb6e9c1b_0, local_t2p_l7144_4647cb632a_1) -> bool:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_same_109_78b8d80ab1"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l7143_1adb6e9c1b_0.get()
            if value_3 is None:
                raise PortableFault(1, None)
            value_4 = value_3.get()
            value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
            value_6 = local_t2p_l7144_4647cb632a_1.get()
            if value_6 is None:
                raise PortableFault(1, None)
            value_7 = value_6.get()
            value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
            value_9 = value_5 == value_8
            value_10 = value_9
            if value_9:
                value_11 = local_t2p_l7143_1adb6e9c1b_0.get()
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                value_13 = (value_12._fields[1].get() if value_12._addressed & (1 << 1) else value_12._fields[1])
                value_14 = local_t2p_l7144_4647cb632a_1.get()
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = value_13 == value_16
                value_10 = value_17
            value_18 = value_10
            if value_10:
                value_19 = local_t2p_l7143_1adb6e9c1b_0.get()
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                value_22 = local_t2p_l7144_4647cb632a_1.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[2].get() if value_23._addressed & (1 << 2) else value_23._fields[2])
                value_25 = value_21 == value_24
                value_18 = value_25
            value_26 = value_18
            if value_18:
                value_27 = local_t2p_l7143_1adb6e9c1b_0.get()
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                value_30 = local_t2p_l7144_4647cb632a_1.get()
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                value_32 = (value_31._fields[3].get() if value_31._addressed & (1 << 3) else value_31._fields[3])
                value_33 = value_29 == value_32
                value_26 = value_33
            value_34 = value_26
            if value_26:
                value_35 = local_t2p_l7143_1adb6e9c1b_0.get()
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                value_38 = local_t2p_l7144_4647cb632a_1.get()
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                value_41 = value_37 == value_40
                value_34 = value_41
            value_42 = value_34
            if value_34:
                value_43 = local_t2p_l7143_1adb6e9c1b_0.get()
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = (value_44._fields[5].get() if value_44._addressed & (1 << 5) else value_44._fields[5])
                value_46 = local_t2p_l7144_4647cb632a_1.get()
                if value_46 is None:
                    raise PortableFault(1, None)
                value_47 = value_46.get()
                value_48 = (value_47._fields[5].get() if value_47._addressed & (1 << 5) else value_47._fields[5])
                value_49 = value_45 == value_48
                value_42 = value_49
            value_50 = value_42
            if value_42:
                value_51 = local_t2p_l7143_1adb6e9c1b_0.get()
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                value_53 = (value_52._fields[6].get() if value_52._addressed & (1 << 6) else value_52._fields[6])
                value_54 = local_t2p_l7144_4647cb632a_1.get()
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                value_56 = (value_55._fields[6].get() if value_55._addressed & (1 << 6) else value_55._fields[6])
                value_57 = value_53 == value_56
                value_50 = value_57
            value_58 = value_50
            if value_50:
                value_59 = local_t2p_l7143_1adb6e9c1b_0.get()
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                value_61 = (value_60._fields[7].get() if value_60._addressed & (1 << 7) else value_60._fields[7])
                value_62 = local_t2p_l7144_4647cb632a_1.get()
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                value_64 = (value_63._fields[7].get() if value_63._addressed & (1 << 7) else value_63._fields[7])
                value_65 = value_61 == value_64
                value_58 = value_65
            _leaf_result = value_58
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7143_1adb6e9c1b_0, local_t2p_l7144_4647cb632a_1, _leaf_result))

_linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89 = False
def fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89(state, local_t2p_l7145_262534f77e_0) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89"
    global _linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89, unit_1724ceb56ad6
    if not _linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        _linked_fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89 = True
    with state._heap.frame(state, (local_t2p_l7145_262534f77e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l7145_262534f77e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_37fa9eb925(state, value_3)
            except (_Return, _Thrown) as _stmt_error:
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
                value_5 = None
                try:
                    value_7 = local_t2p_l7145_262534f77e_0.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                if value_5 is not None:
                    raise value_5
                value_6._cell(6).value = True
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2 = False
def fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2(state, local_t2p_l7146_9b14933544_0, local_t2p_l7147_0f963edd59_1) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2"
    global _linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2, unit_1724ceb56ad6, unit_978244ecfe9e, unit_d5a03790730a
    if not _linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2:
        from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import css_animation_style_5de016674b as unit_d5a03790730a
        _linked_fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2 = True
    with state._heap.frame(state, (local_t2p_l7146_9b14933544_0, local_t2p_l7147_0f963edd59_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l7146_9b14933544_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l7147_0f963edd59_1.get()
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = fn_t2p_rt_browser_animation_css_ts_element__8c64371d13(state, value_4, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l7148_52c2d6a4a7_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l7146_9b14933544_0.get()
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7146_9b14933544_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
                _stmt_stack[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _stmt_stack[-1].append(value_16)
                value_17 = (value_16._fields[0].get() if value_16._addressed & (1 << 0) else value_16._fields[0])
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
                value_21 = (value_20._fields[0].get() if value_20._addressed & (1 << 0) else value_20._fields[0])
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7147_0f963edd59_1.get()
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7146_9b14933544_0.get()
                _stmt_stack[-1].append(value_25)
                if value_25 is None:
                    raise PortableFault(1, None)
                value_26 = value_25.get()
                _stmt_stack[-1].append(value_26)
                value_27 = (value_26._fields[2].get() if value_26._addressed & (1 << 2) else value_26._fields[2])
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d5a03790730a.fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9(state, value_12, value_22, value_24, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l7149_b1a7c1430e_29 = value_29
                _roots.scopes[-1].append(local_t2p_l7149_b1a7c1430e_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l7149_b1a7c1430e_29
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = len(value_32.cells)
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = local_t2p_l7148_52c2d6a4a7_7.get()
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                value_38 = (value_37._fields[1].get() if value_37._addressed & (1 << 1) else value_37._fields[1])
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                value_40 = len(value_39.cells)
                value_41 = int(value_40) & ((1 << 64) - 1)
                value_42 = float(value_41)
                value_43 = value_35 == value_42
                local_t2p_l7150_1b3cd048f8_43 = value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l7150_1b3cd048f8_43
                if value_45:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l7151_150b11d732_45 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_47 = local_t2p_l7151_150b11d732_45
                                    value_48 = local_t2p_l7149_b1a7c1430e_29
                                    if value_48 is None:
                                        raise PortableFault(1, None)
                                    value_49 = value_48.get()
                                    value_50 = len(value_49.cells)
                                    value_51 = int(value_50) & ((1 << 64) - 1)
                                    value_52 = float(value_51)
                                    value_53 = value_47 < value_52
                                    value_54 = value_53
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_54:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l7149_b1a7c1430e_29
                                        if value_55 is None:
                                            raise PortableFault(1, None)
                                        value_56 = value_55.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = local_t2p_l7151_150b11d732_45
                                        value_58 = value_57
                                        if math.isnan(value_58):
                                            value_58 = 0
                                        elif math.isinf(value_58):
                                            value_58 = ((1 << 64) - 1) if value_58 > 0 else 0
                                        else:
                                            value_58 = int(value_58)
                                        value_59 = int(value_58) & ((1 << 64) - 1)
                                        if value_59 < 0 or value_59 >= len(value_56.cells):
                                            raise PortableFault(1, None)
                                        value_60 = value_56.cells[value_59].get()
                                        _stmt_stack[-1].append(value_60)
                                        if value_60 is None:
                                            raise PortableFault(1, None)
                                        value_61 = value_60.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                                        value_63 = local_t2p_l7148_52c2d6a4a7_7.get()
                                        _stmt_stack[-1].append(value_63)
                                        if value_63 is None:
                                            raise PortableFault(1, None)
                                        value_64 = value_63.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = (value_64._fields[1].get() if value_64._addressed & (1 << 1) else value_64._fields[1])
                                        _stmt_stack[-1].append(value_65)
                                        if value_65 is None:
                                            raise PortableFault(1, None)
                                        value_66 = value_65.get()
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = local_t2p_l7151_150b11d732_45
                                        value_68 = value_67
                                        if math.isnan(value_68):
                                            value_68 = 0
                                        elif math.isinf(value_68):
                                            value_68 = ((1 << 64) - 1) if value_68 > 0 else 0
                                        else:
                                            value_68 = int(value_68)
                                        value_69 = int(value_68) & ((1 << 64) - 1)
                                        if value_69 < 0 or value_69 >= len(value_66.cells):
                                            raise PortableFault(1, None)
                                        value_70 = value_66.cells[value_69].get()
                                        _stmt_stack[-1].append(value_70)
                                        if value_70 is None:
                                            raise PortableFault(1, None)
                                        value_71 = value_70.get()
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = (value_71._fields[2].get() if value_71._addressed & (1 << 2) else value_71._fields[2])
                                        value_73 = value_62 != value_72
                                        value_74 = value_73
                                        if not value_73:
                                            value_75 = local_t2p_l7149_b1a7c1430e_29
                                            if value_75 is None:
                                                raise PortableFault(1, None)
                                            value_76 = value_75.get()
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = local_t2p_l7151_150b11d732_45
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
                                            _stmt_stack[-1].append(value_80)
                                            if value_80 is None:
                                                raise PortableFault(1, None)
                                            value_81 = value_80.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                                            value_83 = local_t2p_l7148_52c2d6a4a7_7.get()
                                            _stmt_stack[-1].append(value_83)
                                            if value_83 is None:
                                                raise PortableFault(1, None)
                                            value_84 = value_83.get()
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                                            _stmt_stack[-1].append(value_85)
                                            if value_85 is None:
                                                raise PortableFault(1, None)
                                            value_86 = value_85.get()
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = local_t2p_l7151_150b11d732_45
                                            value_88 = value_87
                                            if math.isnan(value_88):
                                                value_88 = 0
                                            elif math.isinf(value_88):
                                                value_88 = ((1 << 64) - 1) if value_88 > 0 else 0
                                            else:
                                                value_88 = int(value_88)
                                            value_89 = int(value_88) & ((1 << 64) - 1)
                                            if value_89 < 0 or value_89 >= len(value_86.cells):
                                                raise PortableFault(1, None)
                                            value_90 = value_86.cells[value_89].get()
                                            _stmt_stack[-1].append(value_90)
                                            if value_90 is None:
                                                raise PortableFault(1, None)
                                            value_91 = value_90.get()
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = (value_91._fields[1].get() if value_91._addressed & (1 << 1) else value_91._fields[1])
                                            value_93 = value_82 != value_92
                                            value_74 = value_93
                                        value_94 = value_74
                                        if not value_74:
                                            value_95 = local_t2p_l7149_b1a7c1430e_29
                                            if value_95 is None:
                                                raise PortableFault(1, None)
                                            value_96 = value_95.get()
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = local_t2p_l7151_150b11d732_45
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
                                            _stmt_stack[-1].append(value_100)
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = (value_101._fields[0].get() if value_101._addressed & (1 << 0) else value_101._fields[0])
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = local_t2p_l7148_52c2d6a4a7_7.get()
                                            _stmt_stack[-1].append(value_104)
                                            if value_104 is None:
                                                raise PortableFault(1, None)
                                            value_105 = value_104.get()
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = (value_105._fields[1].get() if value_105._addressed & (1 << 1) else value_105._fields[1])
                                            _stmt_stack[-1].append(value_106)
                                            if value_106 is None:
                                                raise PortableFault(1, None)
                                            value_107 = value_106.get()
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = local_t2p_l7151_150b11d732_45
                                            value_109 = value_108
                                            if math.isnan(value_109):
                                                value_109 = 0
                                            elif math.isinf(value_109):
                                                value_109 = ((1 << 64) - 1) if value_109 > 0 else 0
                                            else:
                                                value_109 = int(value_109)
                                            value_110 = int(value_109) & ((1 << 64) - 1)
                                            if value_110 < 0 or value_110 >= len(value_107.cells):
                                                raise PortableFault(1, None)
                                            value_111 = value_107.cells[value_110].get()
                                            _stmt_stack[-1].append(value_111)
                                            if value_111 is None:
                                                raise PortableFault(1, None)
                                            value_112 = value_111.get()
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = (value_112._fields[0].get() if value_112._addressed & (1 << 0) else value_112._fields[0])
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = fn_t2p_rt_browser_animation_css_ts_same_109_78b8d80ab1(state, value_103, value_114)
                                            value_116 = not (value_115)
                                            value_94 = value_116
                                        if value_94:
                                            def value_117():
                                                nonlocal local_t2p_l7150_1b3cd048f8_43, local_t2p_l7151_150b11d732_45
                                                try:
                                                    local_t2p_l7150_1b3cd048f8_43 = False
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_117()
                                        else:
                                            pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_118 = local_t2p_l7151_150b11d732_45
                                        value_119 = value_118 + 1.0
                                        local_t2p_l7151_150b11d732_45 = value_119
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
                value_120 = local_t2p_l7150_1b3cd048f8_43
                if value_120:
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
                with _roots.heap.scope_context:
                    try:
                        value_121 = _Vector([], 0)
                        local_t2p_l7152_3445aa0bfa_121 = _roots.bind(_Cell(value_121))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_123 = _roots.keep(local_t2p_l7152_3445aa0bfa_121)
                    value_124 = value_123
                local_t2p_l7153_74c4e8ba4f_124 = _roots.bind(_Cell(value_124))
            except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = _Vector([], 0)
                        local_t2p_l7154_1ded42d1b1_126 = _roots.bind(_Cell(value_126))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_128 = _roots.keep(local_t2p_l7154_1ded42d1b1_126)
                    value_129 = value_128
                local_t2p_l7155_01e396395e_129 = _roots.bind(_Cell(value_129))
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7156_8dd8acf1ec_130 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_132 = local_t2p_l7156_8dd8acf1ec_130
                            value_133 = local_t2p_l7148_52c2d6a4a7_7.get()
                            if value_133 is None:
                                raise PortableFault(1, None)
                            value_134 = value_133.get()
                            value_135 = (value_134._fields[2].get() if value_134._addressed & (1 << 2) else value_134._fields[2])
                            if value_135 is None:
                                raise PortableFault(1, None)
                            value_136 = value_135.get()
                            value_137 = len(value_136.cells)
                            value_138 = int(value_137) & ((1 << 64) - 1)
                            value_139 = float(value_138)
                            value_140 = value_132 < value_139
                            value_141 = value_140
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_141:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_142 = local_t2p_l7155_01e396395e_129.get()
                                _stmt_stack[-1].append(value_142)
                                if value_142 is None:
                                    raise PortableFault(1, None)
                                value_143 = value_142.get()
                                _stmt_stack[-1].append(value_143)
                                value_144 = value_143.capacity
                                try:
                                    value_143.cells.append(_Cell(False))
                                    value_145 = len(value_143.cells)
                                    value_143.capacity = value_144 if value_145 <= value_144 else max(value_145, max(1, value_144 * 2))
                                    if value_143.capacity != value_144:
                                        value_143.owner = object()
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
                                value_146 = local_t2p_l7156_8dd8acf1ec_130
                                value_147 = value_146 + 1.0
                                local_t2p_l7156_8dd8acf1ec_130 = value_147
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
            with _roots.heap.statement_context:
                try:
                    value_148 = local_t2p_l7149_b1a7c1430e_29
                    if value_148 is None:
                        raise PortableFault(1, None)
                    value_149 = value_148.get()
                    value_150 = len(value_149.cells)
                    value_151 = int(value_150) & ((1 << 64) - 1)
                    value_152 = float(value_151)
                    value_153 = value_152 - 1.0
                    local_t2p_l7157_6ce1a2790f_153 = value_153
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_155 = local_t2p_l7157_6ce1a2790f_153
                            value_156 = value_155 >= 0.0
                            value_157 = value_156
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_157:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_158 = local_t2p_l7149_b1a7c1430e_29
                                    if value_158 is None:
                                        raise PortableFault(1, None)
                                    value_159 = value_158.get()
                                    value_160 = local_t2p_l7157_6ce1a2790f_153
                                    value_161 = value_160
                                    if math.isnan(value_161):
                                        value_161 = 0
                                    elif math.isinf(value_161):
                                        value_161 = ((1 << 64) - 1) if value_161 > 0 else 0
                                    else:
                                        value_161 = int(value_161)
                                    value_162 = int(value_161) & ((1 << 64) - 1)
                                    if value_162 < 0 or value_162 >= len(value_159.cells):
                                        raise PortableFault(1, None)
                                    value_163 = value_159.cells[value_162].get()
                                    local_t2p_l7158_71e094e511_163 = _roots.bind(_Cell(value_163))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_165 = -(1.0)
                                    local_t2p_l7159_843748307f_165 = value_165
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        value_167 = local_t2p_l7148_52c2d6a4a7_7.get()
                                        if value_167 is None:
                                            raise PortableFault(1, None)
                                        value_168 = value_167.get()
                                        value_169 = (value_168._fields[2].get() if value_168._addressed & (1 << 2) else value_168._fields[2])
                                        if value_169 is None:
                                            raise PortableFault(1, None)
                                        value_170 = value_169.get()
                                        value_171 = len(value_170.cells)
                                        value_172 = int(value_171) & ((1 << 64) - 1)
                                        value_173 = float(value_172)
                                        value_174 = value_173 - 1.0
                                        local_t2p_l7160_4254081a2a_174 = value_174
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_176 = local_t2p_l7160_4254081a2a_174
                                                value_177 = value_176 >= 0.0
                                                value_178 = value_177
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_178:
                                                break
                                            try:
                                                def value_179():
                                                    nonlocal local_t2p_l7150_1b3cd048f8_43, local_t2p_l7157_6ce1a2790f_153, local_t2p_l7159_843748307f_165, local_t2p_l7160_4254081a2a_174
                                                    with _roots.heap.statement_context:
                                                        value_180 = local_t2p_l7155_01e396395e_129.get()
                                                        _stmt_stack[-1].append(value_180)
                                                        if value_180 is None:
                                                            raise PortableFault(1, None)
                                                        value_181 = value_180.get()
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = local_t2p_l7160_4254081a2a_174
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
                                                        value_186 = not (value_185)
                                                        value_187 = value_186
                                                        if value_186:
                                                            value_188 = local_t2p_l7148_52c2d6a4a7_7.get()
                                                            _stmt_stack[-1].append(value_188)
                                                            if value_188 is None:
                                                                raise PortableFault(1, None)
                                                            value_189 = value_188.get()
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = (value_189._fields[2].get() if value_189._addressed & (1 << 2) else value_189._fields[2])
                                                            _stmt_stack[-1].append(value_190)
                                                            if value_190 is None:
                                                                raise PortableFault(1, None)
                                                            value_191 = value_190.get()
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = local_t2p_l7160_4254081a2a_174
                                                            value_193 = value_192
                                                            if math.isnan(value_193):
                                                                value_193 = 0
                                                            elif math.isinf(value_193):
                                                                value_193 = ((1 << 64) - 1) if value_193 > 0 else 0
                                                            else:
                                                                value_193 = int(value_193)
                                                            value_194 = int(value_193) & ((1 << 64) - 1)
                                                            if value_194 < 0 or value_194 >= len(value_191.cells):
                                                                raise PortableFault(1, None)
                                                            value_195 = value_191.cells[value_194].get()
                                                            _stmt_stack[-1].append(value_195)
                                                            if value_195 is None:
                                                                raise PortableFault(1, None)
                                                            value_196 = value_195.get()
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = (value_196._fields[6].get() if value_196._addressed & (1 << 6) else value_196._fields[6])
                                                            value_198 = not (value_197)
                                                            value_187 = value_198
                                                        value_199 = value_187
                                                        if value_187:
                                                            value_200 = local_t2p_l7148_52c2d6a4a7_7.get()
                                                            _stmt_stack[-1].append(value_200)
                                                            if value_200 is None:
                                                                raise PortableFault(1, None)
                                                            value_201 = value_200.get()
                                                            _stmt_stack[-1].append(value_201)
                                                            value_202 = (value_201._fields[2].get() if value_201._addressed & (1 << 2) else value_201._fields[2])
                                                            _stmt_stack[-1].append(value_202)
                                                            if value_202 is None:
                                                                raise PortableFault(1, None)
                                                            value_203 = value_202.get()
                                                            _stmt_stack[-1].append(value_203)
                                                            value_204 = local_t2p_l7160_4254081a2a_174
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
                                                            _stmt_stack[-1].append(value_207)
                                                            if value_207 is None:
                                                                raise PortableFault(1, None)
                                                            value_208 = value_207.get()
                                                            _stmt_stack[-1].append(value_208)
                                                            value_209 = (value_208._fields[4].get() if value_208._addressed & (1 << 4) else value_208._fields[4])
                                                            _stmt_stack[-1].append(value_209)
                                                            if value_209 is None:
                                                                raise PortableFault(1, None)
                                                            value_210 = value_209.get()
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = (value_210._fields[0].get() if value_210._addressed & (1 << 0) else value_210._fields[0])
                                                            value_212 = local_t2p_l7158_71e094e511_163.get()
                                                            _stmt_stack[-1].append(value_212)
                                                            if value_212 is None:
                                                                raise PortableFault(1, None)
                                                            value_213 = value_212.get()
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = (value_213._fields[0].get() if value_213._addressed & (1 << 0) else value_213._fields[0])
                                                            _stmt_stack[-1].append(value_214)
                                                            if value_214 is None:
                                                                raise PortableFault(1, None)
                                                            value_215 = value_214.get()
                                                            _stmt_stack[-1].append(value_215)
                                                            value_216 = (value_215._fields[0].get() if value_215._addressed & (1 << 0) else value_215._fields[0])
                                                            value_217 = value_211 == value_216
                                                            value_199 = value_217
                                                        if value_199:
                                                            try:
                                                                value_218 = local_t2p_l7160_4254081a2a_174
                                                                local_t2p_l7159_843748307f_165 = value_218
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                        else:
                                                            pass
                                                value_179()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_219():
                                                    nonlocal local_t2p_l7150_1b3cd048f8_43, local_t2p_l7157_6ce1a2790f_153, local_t2p_l7159_843748307f_165, local_t2p_l7160_4254081a2a_174
                                                    try:
                                                        value_220 = local_t2p_l7160_4254081a2a_174
                                                        value_221 = value_220 - 1.0
                                                        local_t2p_l7160_4254081a2a_174 = value_221
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_219()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_222 = local_t2p_l7159_843748307f_165
                                    value_223 = value_222 < 0.0
                                    if value_223:
                                        def value_224():
                                            nonlocal local_t2p_l7150_1b3cd048f8_43, local_t2p_l7157_6ce1a2790f_153, local_t2p_l7159_843748307f_165
                                            with _roots.heap.statement_context:
                                                value_225 = local_t2p_l7153_74c4e8ba4f_124.get()
                                                _stmt_stack[-1].append(value_225)
                                                if value_225 is None:
                                                    raise PortableFault(1, None)
                                                value_226 = value_225.get()
                                                _stmt_stack[-1].append(value_226)
                                                value_227 = local_t2p_l7146_9b14933544_0.get()
                                                _stmt_stack[-1].append(value_227)
                                                if value_227 is None:
                                                    raise PortableFault(1, None)
                                                value_228 = value_227.get()
                                                _stmt_stack[-1].append(value_228)
                                                value_229 = (value_228._fields[0].get() if value_228._addressed & (1 << 0) else value_228._fields[0])
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = _Cell(value_229)
                                                _stmt_stack[-1].append(value_230)
                                                value_231 = local_t2p_l7147_0f963edd59_1.get()
                                                value_232 = _Cell(value_231)
                                                _stmt_stack[-1].append(value_232)
                                                value_233 = local_t2p_l7158_71e094e511_163.get()
                                                _stmt_stack[-1].append(value_233)
                                                if value_233 is None:
                                                    raise PortableFault(1, None)
                                                value_234 = value_233.get()
                                                _stmt_stack[-1].append(value_234)
                                                value_235 = (value_234._fields[0].get() if value_234._addressed & (1 << 0) else value_234._fields[0])
                                                _stmt_stack[-1].append(value_235)
                                                value_236 = _Cell(value_235)
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = _Cell(True)
                                                _stmt_stack[-1].append(value_237)
                                                value_238 = local_t2p_l7158_71e094e511_163.get()
                                                _stmt_stack[-1].append(value_238)
                                                if value_238 is None:
                                                    raise PortableFault(1, None)
                                                value_239 = value_238.get()
                                                _stmt_stack[-1].append(value_239)
                                                value_240 = (value_239._fields[2].get() if value_239._addressed & (1 << 2) else value_239._fields[2])
                                                value_241 = _Cell(value_240)
                                                _stmt_stack[-1].append(value_241)
                                                value_242 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_9912f75c31(state, value_230, value_232, value_236, value_237, value_241)
                                                _stmt_stack[-1].append(value_242)
                                                value_243 = value_226.capacity
                                                try:
                                                    value_226.cells.append(_Cell(value_242))
                                                    value_244 = len(value_226.cells)
                                                    value_226.capacity = value_243 if value_244 <= value_243 else max(value_244, max(1, value_243 * 2))
                                                    if value_226.capacity != value_243:
                                                        value_226.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_224()
                                    else:
                                        def value_245():
                                            nonlocal local_t2p_l7150_1b3cd048f8_43, local_t2p_l7157_6ce1a2790f_153, local_t2p_l7159_843748307f_165
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_246 = local_t2p_l7148_52c2d6a4a7_7.get()
                                                    if value_246 is None:
                                                        raise PortableFault(1, None)
                                                    value_247 = value_246.get()
                                                    value_248 = (value_247._fields[2].get() if value_247._addressed & (1 << 2) else value_247._fields[2])
                                                    if value_248 is None:
                                                        raise PortableFault(1, None)
                                                    value_249 = value_248.get()
                                                    value_250 = local_t2p_l7159_843748307f_165
                                                    value_251 = value_250
                                                    if math.isnan(value_251):
                                                        value_251 = 0
                                                    elif math.isinf(value_251):
                                                        value_251 = ((1 << 64) - 1) if value_251 > 0 else 0
                                                    else:
                                                        value_251 = int(value_251)
                                                    value_252 = int(value_251) & ((1 << 64) - 1)
                                                    if value_252 < 0 or value_252 >= len(value_249.cells):
                                                        raise PortableFault(1, None)
                                                    value_253 = value_249.cells[value_252].get()
                                                    local_t2p_l7161_a0344ed164_253 = value_253
                                                    _roots.scopes[-1].append(local_t2p_l7161_a0344ed164_253)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_255 = None
                                                    try:
                                                        value_257 = local_t2p_l7155_01e396395e_129.get()
                                                        if value_257 is None:
                                                            raise PortableFault(1, None)
                                                        value_258 = value_257.get()
                                                        value_256 = value_258
                                                    except PortableFault as value_259:
                                                        value_255 = value_259
                                                        value_256 = None
                                                    value_260 = local_t2p_l7159_843748307f_165
                                                    value_261 = value_260
                                                    if math.isnan(value_261):
                                                        value_261 = 0
                                                    elif math.isinf(value_261):
                                                        value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                                    else:
                                                        value_261 = int(value_261)
                                                    value_262 = int(value_261) & ((1 << 64) - 1)
                                                    if value_255 is not None:
                                                        raise value_255
                                                    if value_262 < 0 or value_262 >= len(value_256.cells):
                                                        raise PortableFault(1, None)
                                                    value_256.cells[value_262].value = True
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_263 = local_t2p_l7161_a0344ed164_253
                                                    if value_263 is None:
                                                        raise PortableFault(1, None)
                                                    value_264 = value_263.get()
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = (value_264._fields[4].get() if value_264._addressed & (1 << 4) else value_264._fields[4])
                                                    _stmt_stack[-1].append(value_265)
                                                    if value_265 is None:
                                                        raise PortableFault(1, None)
                                                    value_266 = value_265.get()
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = (value_266._fields[7].get() if value_266._addressed & (1 << 7) else value_266._fields[7])
                                                    value_268 = local_t2p_l7158_71e094e511_163.get()
                                                    _stmt_stack[-1].append(value_268)
                                                    if value_268 is None:
                                                        raise PortableFault(1, None)
                                                    value_269 = value_268.get()
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = (value_269._fields[0].get() if value_269._addressed & (1 << 0) else value_269._fields[0])
                                                    _stmt_stack[-1].append(value_270)
                                                    if value_270 is None:
                                                        raise PortableFault(1, None)
                                                    value_271 = value_270.get()
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = (value_271._fields[7].get() if value_271._addressed & (1 << 7) else value_271._fields[7])
                                                    value_273 = value_267 != value_272
                                                    if value_273:
                                                        with _roots.heap.statement_context:
                                                            value_274 = _Cell("t2p: CSS play-state changes require their rendering task protocol")
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_274)
                                                            _stmt_stack[-1].append(value_275)
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    value_276 = local_t2p_l7158_71e094e511_163.get()
                                                    _stmt_stack[-1].append(value_276)
                                                    if value_276 is None:
                                                        raise PortableFault(1, None)
                                                    value_277 = value_276.get()
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = (value_277._fields[0].get() if value_277._addressed & (1 << 0) else value_277._fields[0])
                                                    _stmt_stack[-1].append(value_278)
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_jsAnim_96376f129e(state, value_279)
                                                try:
                                                    value_281 = None
                                                    try:
                                                        value_283 = local_t2p_l7161_a0344ed164_253
                                                        if value_283 is None:
                                                            raise PortableFault(1, None)
                                                        value_284 = value_283.get()
                                                        value_282 = value_284
                                                    except PortableFault as value_285:
                                                        value_281 = value_285
                                                        value_282 = None
                                                    value_286 = local_t2p_l7158_71e094e511_163.get()
                                                    if value_286 is None:
                                                        raise PortableFault(1, None)
                                                    value_287 = value_286.get()
                                                    value_288 = (value_287._fields[0].get() if value_287._addressed & (1 << 0) else value_287._fields[0])
                                                    if value_281 is not None:
                                                        raise value_281
                                                    value_282._cell(4).value = value_288
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                try:
                                                    value_289 = None
                                                    try:
                                                        value_291 = local_t2p_l7161_a0344ed164_253
                                                        if value_291 is None:
                                                            raise PortableFault(1, None)
                                                        value_292 = value_291.get()
                                                        value_290 = value_292
                                                    except PortableFault as value_293:
                                                        value_289 = value_293
                                                        value_290 = None
                                                    value_294 = local_t2p_l7158_71e094e511_163.get()
                                                    if value_294 is None:
                                                        raise PortableFault(1, None)
                                                    value_295 = value_294.get()
                                                    value_296 = (value_295._fields[2].get() if value_295._addressed & (1 << 2) else value_295._fields[2])
                                                    if value_289 is not None:
                                                        raise value_289
                                                    value_290._cell(17).value = value_296
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_297 = local_t2p_l7153_74c4e8ba4f_124.get()
                                                    _stmt_stack[-1].append(value_297)
                                                    if value_297 is None:
                                                        raise PortableFault(1, None)
                                                    value_298 = value_297.get()
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = local_t2p_l7161_a0344ed164_253
                                                    value_300 = value_298.capacity
                                                    try:
                                                        value_298.cells.append(_Cell(value_299))
                                                        value_301 = len(value_298.cells)
                                                        value_298.capacity = value_300 if value_301 <= value_300 else max(value_301, max(1, value_300 * 2))
                                                        if value_298.capacity != value_300:
                                                            value_298.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                        value_245()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_302 = local_t2p_l7157_6ce1a2790f_153
                                value_303 = value_302 - 1.0
                                local_t2p_l7157_6ce1a2790f_153 = value_303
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
                try:
                    local_t2p_l7162_bf23abc8d6_303 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_305 = local_t2p_l7162_bf23abc8d6_303
                            value_306 = local_t2p_l7148_52c2d6a4a7_7.get()
                            if value_306 is None:
                                raise PortableFault(1, None)
                            value_307 = value_306.get()
                            value_308 = (value_307._fields[2].get() if value_307._addressed & (1 << 2) else value_307._fields[2])
                            if value_308 is None:
                                raise PortableFault(1, None)
                            value_309 = value_308.get()
                            value_310 = len(value_309.cells)
                            value_311 = int(value_310) & ((1 << 64) - 1)
                            value_312 = float(value_311)
                            value_313 = value_305 < value_312
                            value_314 = value_313
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_314:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_315 = local_t2p_l7155_01e396395e_129.get()
                                _stmt_stack[-1].append(value_315)
                                if value_315 is None:
                                    raise PortableFault(1, None)
                                value_316 = value_315.get()
                                _stmt_stack[-1].append(value_316)
                                value_317 = local_t2p_l7162_bf23abc8d6_303
                                value_318 = value_317
                                if math.isnan(value_318):
                                    value_318 = 0
                                elif math.isinf(value_318):
                                    value_318 = ((1 << 64) - 1) if value_318 > 0 else 0
                                else:
                                    value_318 = int(value_318)
                                value_319 = int(value_318) & ((1 << 64) - 1)
                                if value_319 < 0 or value_319 >= len(value_316.cells):
                                    raise PortableFault(1, None)
                                value_320 = value_316.cells[value_319].get()
                                value_321 = not (value_320)
                                if value_321:
                                    with _roots.heap.statement_context:
                                        value_322 = local_t2p_l7148_52c2d6a4a7_7.get()
                                        _stmt_stack[-1].append(value_322)
                                        if value_322 is None:
                                            raise PortableFault(1, None)
                                        value_323 = value_322.get()
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = (value_323._fields[2].get() if value_323._addressed & (1 << 2) else value_323._fields[2])
                                        _stmt_stack[-1].append(value_324)
                                        if value_324 is None:
                                            raise PortableFault(1, None)
                                        value_325 = value_324.get()
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = local_t2p_l7162_bf23abc8d6_303
                                        value_327 = value_326
                                        if math.isnan(value_327):
                                            value_327 = 0
                                        elif math.isinf(value_327):
                                            value_327 = ((1 << 64) - 1) if value_327 > 0 else 0
                                        else:
                                            value_327 = int(value_327)
                                        value_328 = int(value_327) & ((1 << 64) - 1)
                                        if value_328 < 0 or value_328 >= len(value_325.cells):
                                            raise PortableFault(1, None)
                                        value_329 = value_325.cells[value_328].get()
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _Cell(value_329)
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89(state, value_330)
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
                                value_332 = local_t2p_l7162_bf23abc8d6_303
                                value_333 = value_332 + 1.0
                                local_t2p_l7162_bf23abc8d6_303 = value_333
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
                        value_334 = _Vector([], 0)
                        local_t2p_l7163_fd5d5562c4_334 = _roots.bind(_Cell(value_334))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_336 = _roots.keep(local_t2p_l7163_fd5d5562c4_334)
                    value_337 = value_336
                local_t2p_l7164_4eaa8ab548_337 = value_337
                _roots.scopes[-1].append(local_t2p_l7164_4eaa8ab548_337)
            except (_Return, _Thrown) as _stmt_error:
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
                    value_339 = local_t2p_l7153_74c4e8ba4f_124.get()
                    if value_339 is None:
                        raise PortableFault(1, None)
                    value_340 = value_339.get()
                    value_341 = len(value_340.cells)
                    value_342 = int(value_341) & ((1 << 64) - 1)
                    value_343 = float(value_342)
                    value_344 = value_343 - 1.0
                    local_t2p_l7165_4e7933e32b_344 = value_344
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_346 = local_t2p_l7165_4e7933e32b_344
                            value_347 = value_346 >= 0.0
                            value_348 = value_347
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_348:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_349 = local_t2p_l7164_4eaa8ab548_337
                                if value_349 is None:
                                    raise PortableFault(1, None)
                                value_350 = value_349.get()
                                _stmt_stack[-1].append(value_350)
                                value_351 = local_t2p_l7153_74c4e8ba4f_124.get()
                                _stmt_stack[-1].append(value_351)
                                if value_351 is None:
                                    raise PortableFault(1, None)
                                value_352 = value_351.get()
                                _stmt_stack[-1].append(value_352)
                                value_353 = local_t2p_l7165_4e7933e32b_344
                                value_354 = value_353
                                if math.isnan(value_354):
                                    value_354 = 0
                                elif math.isinf(value_354):
                                    value_354 = ((1 << 64) - 1) if value_354 > 0 else 0
                                else:
                                    value_354 = int(value_354)
                                value_355 = int(value_354) & ((1 << 64) - 1)
                                if value_355 < 0 or value_355 >= len(value_352.cells):
                                    raise PortableFault(1, None)
                                value_356 = value_352.cells[value_355].get()
                                _stmt_stack[-1].append(value_356)
                                value_357 = value_350.capacity
                                try:
                                    value_350.cells.append(_Cell(value_356))
                                    value_358 = len(value_350.cells)
                                    value_350.capacity = value_357 if value_358 <= value_357 else max(value_358, max(1, value_357 * 2))
                                    if value_350.capacity != value_357:
                                        value_350.owner = object()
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
                                value_359 = local_t2p_l7165_4e7933e32b_344
                                value_360 = value_359 - 1.0
                                local_t2p_l7165_4e7933e32b_344 = value_360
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
                value_361 = None
                try:
                    value_363 = local_t2p_l7148_52c2d6a4a7_7.get()
                    if value_363 is None:
                        raise PortableFault(1, None)
                    value_364 = value_363.get()
                    value_362 = value_364
                except PortableFault as value_365:
                    value_361 = value_365
                    value_362 = None
                value_366 = local_t2p_l7149_b1a7c1430e_29
                if value_361 is not None:
                    raise value_361
                value_362._cell(1).value = value_366
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_367 = None
                try:
                    value_369 = local_t2p_l7148_52c2d6a4a7_7.get()
                    if value_369 is None:
                        raise PortableFault(1, None)
                    value_370 = value_369.get()
                    value_368 = value_370
                except PortableFault as value_371:
                    value_367 = value_371
                    value_368 = None
                value_372 = local_t2p_l7164_4eaa8ab548_337
                if value_367 is not None:
                    raise value_367
                value_368._cell(2).value = value_372
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19 = False
def fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, local_t2p_l7166_5aa28a762c_0, local_t2p_l7167_923515021c_1, local_t2p_l7168_647df12488_2, local_t2p_l7169_0fdde1d347_3) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19"
    global _linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19 = True
    with state._heap.frame(state, (local_t2p_l7166_5aa28a762c_0, local_t2p_l7167_923515021c_1, local_t2p_l7168_647df12488_2, local_t2p_l7169_0fdde1d347_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7166_5aa28a762c_0.get()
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
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                _stmt_stack[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _stmt_stack[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _stmt_stack[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7167_923515021c_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l7170_251c9fbe61_17 = value_17
                _roots.scopes[-1].append(local_t2p_l7170_251c9fbe61_17)
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l7170_251c9fbe61_17
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19.get()
                _stmt_stack[-1].append(value_20)
                value_21 = (value_20._fields[2].get() if value_20._addressed & (1 << 2) else value_20._fields[2])
                value_22 = value_21 != ""
                if value_22:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l7169_0fdde1d347_3.get()
                        _stmt_stack[-1].append(value_23)
                        if value_23 is None:
                            raise PortableFault(1, None)
                        value_24 = value_23.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l7167_923515021c_1.get()
                        value_26 = value_24.capacity
                        try:
                            value_24.cells.append(_Cell(value_25))
                            value_27 = len(value_24.cells)
                            value_24.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
                            if value_24.capacity != value_26:
                                value_24.owner = object()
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
                value_28 = local_t2p_l7168_647df12488_2.get()
                if value_28:
                    _stmt_stack.append([])
                    try:
                        try:
                            local_t2p_l7171_8a5bb8025d_28 = 0.0
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            while True:
                                try:
                                    value_30 = local_t2p_l7171_8a5bb8025d_28
                                    value_31 = local_t2p_l7170_251c9fbe61_17
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    value_33 = (value_32._fields[6].get() if value_32._addressed & (1 << 6) else value_32._fields[6])
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    value_35 = len(value_34.cells)
                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                    value_37 = float(value_36)
                                    value_38 = value_30 < value_37
                                    value_39 = value_38
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_39:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l7166_5aa28a762c_0.get()
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l7170_251c9fbe61_17
                                        if value_42 is None:
                                            raise PortableFault(1, None)
                                        value_43 = value_42.get()
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = (value_43._fields[6].get() if value_43._addressed & (1 << 6) else value_43._fields[6])
                                        _stmt_stack[-1].append(value_44)
                                        if value_44 is None:
                                            raise PortableFault(1, None)
                                        value_45 = value_44.get()
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l7171_8a5bb8025d_28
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
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _Cell(True)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l7169_0fdde1d347_3.get()
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, value_41, value_50, value_51, value_53)
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_55 = local_t2p_l7171_8a5bb8025d_28
                                        value_56 = value_55 + 1.0
                                        local_t2p_l7171_8a5bb8025d_28 = value_56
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb = False
def fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb(state, local_t2p_l7172_37b63c69c7_0, local_t2p_l7173_bb697a05f7_1, local_t2p_l7174_e547716525_2, local_t2p_l7175_4c7889a222_3):
    "Generated function: fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb"
    global _linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb, unit_79b938eedb28
    if not _linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb:
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        _linked_fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb = True
    with state._heap.frame(state, (local_t2p_l7172_37b63c69c7_0, local_t2p_l7173_bb697a05f7_1, local_t2p_l7174_e547716525_2, local_t2p_l7175_4c7889a222_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l7172_37b63c69c7_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = local_t2p_l7173_bb697a05f7_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssProgram_8202____eed080eb73(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l7174_e547716525_2.get()
                        _stmt_stack[-1].append(value_9)
                        with _roots.heap.scope_context:
                            try:
                                value_10 = _Vector([], 0)
                                local_t2p_l7176_e7e562490e_10 = _roots.bind(_Cell(value_10))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_12 = _roots.keep(local_t2p_l7176_e7e562490e_10)
                            value_13 = value_12
                        value_14 = local_t2p_l7175_4c7889a222_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _roots.keep(Type_t2p_rt_browser_animation_css_ts_JsCssAni_f7bf0a5967(value_5, value_8, value_9, value_13, value_14))
                        local_t2p_l7177_0cf7303260_15 = _roots.bind(_Cell(value_15))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l7177_0cf7303260_15)
                    value_18 = value_17
                local_t2p_l7178_d582877f36_18 = value_18
                _roots.scopes[-1].append(local_t2p_l7178_d582877f36_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = None
                try:
                    value_22 = local_t2p_l7172_37b63c69c7_0.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_21 = value_23
                except PortableFault as value_24:
                    value_20 = value_24
                    value_21 = None
                def value_25():
                    def invoke():
                        return fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f(state)
                    def clone():
                        return value_25()
                    return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f), (state, ))
                value_26 = _roots.keep(value_25())
                if value_20 is not None:
                    raise value_20
                value_21._cell(12).value = value_26
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = None
                try:
                    value_29 = local_t2p_l7172_37b63c69c7_0.get()
                    _stmt_stack[-1].append(value_29)
                    if value_29 is None:
                        raise PortableFault(1, None)
                    value_30 = value_29.get()
                    _stmt_stack[-1].append(value_30)
                    value_28 = value_30
                except PortableFault as value_31:
                    value_27 = value_31
                    value_28 = None
                value_32 = local_t2p_l7178_d582877f36_18
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                if value_27 is not None:
                    raise value_27
                value_28._cell(10).value = value_37
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = None
                try:
                    value_40 = local_t2p_l7172_37b63c69c7_0.get()
                    _stmt_stack[-1].append(value_40)
                    if value_40 is None:
                        raise PortableFault(1, None)
                    value_41 = value_40.get()
                    _stmt_stack[-1].append(value_41)
                    value_39 = value_41
                except PortableFault as value_42:
                    value_38 = value_42
                    value_39 = None
                value_43 = local_t2p_l7172_37b63c69c7_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7178_d582877f36_18
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        return value_47(value_49, value_51)
                    return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48), (state, capture0, capture1,))
                value_52 = _roots.keep(value_47(value_44, value_46))
                if value_38 is not None:
                    raise value_38
                value_39._cell(11).value = value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l7172_37b63c69c7_0.get()
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                value_57 = (value_56._fields[1].get() if value_56._addressed & (1 << 1) else value_56._fields[1])
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                value_59 = (value_58._fields[0].get() if value_58._addressed & (1 << 0) else value_58._fields[0])
                local_t2p_l7179_c9787ce4df_59 = value_59
                _roots.scopes[-1].append(local_t2p_l7179_c9787ce4df_59)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_61 = local_t2p_l7179_c9787ce4df_59
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                value_63 = (value_62._fields[7].get() if value_62._addressed & (1 << 7) else value_62._fields[7])
                local_t2p_l7180_4011bd3b6d_63 = value_63
                _roots.scopes[-1].append(local_t2p_l7180_4011bd3b6d_63)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_65 = None
                try:
                    value_67 = local_t2p_l7179_c9787ce4df_59
                    if value_67 is None:
                        raise PortableFault(1, None)
                    value_68 = value_67.get()
                    _stmt_stack[-1].append(value_68)
                    value_66 = value_68
                except PortableFault as value_69:
                    value_65 = value_69
                    value_66 = None
                value_70 = local_t2p_l7178_d582877f36_18
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l7179_c9787ce4df_59
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l7180_4011bd3b6d_63
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                def value_76(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_77 = capture0.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture1.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture2.get()
                        value_82 = value_81.clone() if value_81 is not None else None
                        value_83 = _Cell(value_82)
                        return value_76(value_78, value_80, value_83)
                    return _Function(fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea, invoke, clone, state._function_code(fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea), (state, capture0, capture1, capture2,))
                value_84 = _roots.keep(value_76(value_71, value_73, value_75))
                if value_65 is not None:
                    raise value_65
                value_66._cell(7).value = value_84
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l7178_d582877f36_18
                _roots.operands[0].append(value_85)
                return value_85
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

_linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f = False
def fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f(state) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f"
    global _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_98ac48d41f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p: CSS rendering updates require native style/frame scheduling")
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

def fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838(state, local_t2p_l7181_5af05d8c0f_0, local_t2p_l7182_103c2a0a7b_1, local_t2p_l7183_6b2b7ba4bd_2) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_09321f4838"
    with state._heap.frame(state, (local_t2p_l7181_5af05d8c0f_0, local_t2p_l7182_103c2a0a7b_1, local_t2p_l7183_6b2b7ba4bd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7181_5af05d8c0f_0.get()
                _stmt_stack[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _stmt_stack[-1].append(value_5)
                value_6 = (value_5._fields[4].get() if value_5._addressed & (1 << 4) else value_5._fields[4])
                _stmt_stack[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
            except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = _Vector([], 0)
                        local_t2p_l7184_198ce0e1aa_8 = _roots.bind(_Cell(value_8))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l7184_198ce0e1aa_8)
                    value_11 = value_10
                local_t2p_l7185_f49fd77a01_11 = value_11
                _roots.scopes[-1].append(local_t2p_l7185_f49fd77a01_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l7181_5af05d8c0f_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7182_103c2a0a7b_1.get()
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7183_6b2b7ba4bd_2.get()
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7185_f49fd77a01_11
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, value_14, value_16, value_18, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7186_13711dfe5d_21 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_23 = local_t2p_l7186_13711dfe5d_21
                            value_24 = local_t2p_l7185_f49fd77a01_11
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
                                value_31 = local_t2p_l7181_5af05d8c0f_0.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l7185_f49fd77a01_11
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l7186_13711dfe5d_21
                                value_36 = value_35
                                if math.isnan(value_36):
                                    value_36 = 0
                                elif math.isinf(value_36):
                                    value_36 = ((1 << 64) - 1) if value_36 > 0 else 0
                                else:
                                    value_36 = int(value_36)
                                value_37 = int(value_36) & ((1 << 64) - 1)
                                if value_37 < 0 or value_37 >= len(value_34.cells):
                                    raise PortableFault(1, None)
                                value_38 = value_34.cells[value_37].get()
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = fn_t2p_rt_browser_animation_css_ts_synchron_11f44b52c2(state, value_32, value_39)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_41 = local_t2p_l7186_13711dfe5d_21
                                value_42 = value_41 + 1.0
                                local_t2p_l7186_13711dfe5d_21 = value_42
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48 = False
def fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48(state, local_t2p_l7187_5423d51729_0, local_t2p_l7188_b9119e8e7c_1, local_t2p_l7189_cc60dafece_2, local_t2p_l7190_ecf5ead273_3):
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48"
    global _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_7d6d4c8f48 = True
    with state._heap.frame(state, (local_t2p_l7187_5423d51729_0, local_t2p_l7188_b9119e8e7c_1, local_t2p_l7189_cc60dafece_2, local_t2p_l7190_ecf5ead273_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                try:
                    local_t2p_l7191_f959b14cb8_4 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    while True:
                        try:
                            value_6 = local_t2p_l7191_f959b14cb8_4
                            value_7 = local_t2p_l7187_5423d51729_0.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = (value_8._fields[7].get() if value_8._addressed & (1 << 7) else value_8._fields[7])
                            if value_9 is None:
                                raise PortableFault(1, None)
                            value_10 = value_9.get()
                            value_11 = len(value_10.cells)
                            value_12 = int(value_11) & ((1 << 64) - 1)
                            value_13 = float(value_12)
                            value_14 = value_6 < value_13
                            value_15 = value_14
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_15:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l7187_5423d51729_0.get()
                                _stmt_stack[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                                _stmt_stack[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l7191_f959b14cb8_4
                                value_21 = value_20
                                if math.isnan(value_21):
                                    value_21 = 0
                                elif math.isinf(value_21):
                                    value_21 = ((1 << 64) - 1) if value_21 > 0 else 0
                                else:
                                    value_21 = int(value_21)
                                value_22 = int(value_21) & ((1 << 64) - 1)
                                if value_22 < 0 or value_22 >= len(value_19.cells):
                                    raise PortableFault(1, None)
                                value_23 = value_19.cells[value_22].get()
                                _stmt_stack[-1].append(value_23)
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = (value_24._fields[5].get() if value_24._addressed & (1 << 5) else value_24._fields[5])
                                value_26 = not (value_25)
                                value_27 = value_26
                                if value_26:
                                    value_28 = local_t2p_l7187_5423d51729_0.get()
                                    _stmt_stack[-1].append(value_28)
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = (value_29._fields[7].get() if value_29._addressed & (1 << 7) else value_29._fields[7])
                                    _stmt_stack[-1].append(value_30)
                                    if value_30 is None:
                                        raise PortableFault(1, None)
                                    value_31 = value_30.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l7191_f959b14cb8_4
                                    value_33 = value_32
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
                                    _stmt_stack[-1].append(value_35)
                                    if value_35 is None:
                                        raise PortableFault(1, None)
                                    value_36 = value_35.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = (value_36._fields[13].get() if value_36._addressed & (1 << 13) else value_36._fields[13])
                                    value_38 = not (value_37)
                                    value_27 = value_38
                                if value_27:
                                    with _roots.heap.statement_context:
                                        value_39 = _Cell("t2p: mixed script/CSS animation composite ordering requires admission")
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_39)
                                        _stmt_stack[-1].append(value_40)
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
                                value_41 = local_t2p_l7191_f959b14cb8_4
                                value_42 = value_41 + 1.0
                                local_t2p_l7191_f959b14cb8_4 = value_42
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
                        value_43 = _Vector([], 0)
                        local_t2p_l7192_c034bb5975_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l7192_c034bb5975_43)
                    value_46 = value_45
                local_t2p_l7193_0457cbe106_46 = value_46
                _roots.scopes[-1].append(local_t2p_l7193_0457cbe106_46)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = _Vector([], 0)
                        local_t2p_l7194_2e3729dbb4_48 = _roots.bind(_Cell(value_48))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = _roots.keep(local_t2p_l7194_2e3729dbb4_48)
                    value_51 = value_50
                local_t2p_l7195_96f06ecf15_51 = _roots.bind(_Cell(value_51))
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l7188_b9119e8e7c_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7189_cc60dafece_2.get()
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7190_ecf5ead273_3.get()
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7193_0457cbe106_46
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = fn_t2p_rt_browser_animation_css_ts_nodes_29_5958d5ac19(state, value_54, value_56, value_58, value_60)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7196_032b168592_61 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_63 = local_t2p_l7196_032b168592_61
                            value_64 = local_t2p_l7193_0457cbe106_46
                            if value_64 is None:
                                raise PortableFault(1, None)
                            value_65 = value_64.get()
                            value_66 = len(value_65.cells)
                            value_67 = int(value_66) & ((1 << 64) - 1)
                            value_68 = float(value_67)
                            value_69 = value_63 < value_68
                            value_70 = value_69
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_70:
                            break
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l7188_b9119e8e7c_1.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l7193_0457cbe106_46
                                    if value_73 is None:
                                        raise PortableFault(1, None)
                                    value_74 = value_73.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = local_t2p_l7196_032b168592_61
                                    value_76 = value_75
                                    if math.isnan(value_76):
                                        value_76 = 0
                                    elif math.isinf(value_76):
                                        value_76 = ((1 << 64) - 1) if value_76 > 0 else 0
                                    else:
                                        value_76 = int(value_76)
                                    value_77 = int(value_76) & ((1 << 64) - 1)
                                    if value_77 < 0 or value_77 >= len(value_74.cells):
                                        raise PortableFault(1, None)
                                    value_78 = value_74.cells[value_77].get()
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = fn_t2p_rt_browser_animation_css_ts_element__8c64371d13(state, value_72, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    local_t2p_l7197_fe5f37f949_80 = _roots.bind(_Cell(value_80))
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l7198_78e6e6fbc1_81 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_83 = local_t2p_l7198_78e6e6fbc1_81
                                                value_84 = local_t2p_l7197_fe5f37f949_80.get()
                                                if value_84 is None:
                                                    raise PortableFault(1, None)
                                                value_85 = value_84.get()
                                                value_86 = (value_85._fields[2].get() if value_85._addressed & (1 << 2) else value_85._fields[2])
                                                if value_86 is None:
                                                    raise PortableFault(1, None)
                                                value_87 = value_86.get()
                                                value_88 = len(value_87.cells)
                                                value_89 = int(value_88) & ((1 << 64) - 1)
                                                value_90 = float(value_89)
                                                value_91 = value_83 < value_90
                                                value_92 = value_91
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_92:
                                                break
                                            try:
                                                def value_93():
                                                    nonlocal local_t2p_l7196_032b168592_61, local_t2p_l7198_78e6e6fbc1_81
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l7195_96f06ecf15_51.get()
                                                        _stmt_stack[-1].append(value_94)
                                                        if value_94 is None:
                                                            raise PortableFault(1, None)
                                                        value_95 = value_94.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = local_t2p_l7197_fe5f37f949_80.get()
                                                        _stmt_stack[-1].append(value_96)
                                                        if value_96 is None:
                                                            raise PortableFault(1, None)
                                                        value_97 = value_96.get()
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = (value_97._fields[2].get() if value_97._addressed & (1 << 2) else value_97._fields[2])
                                                        _stmt_stack[-1].append(value_98)
                                                        if value_98 is None:
                                                            raise PortableFault(1, None)
                                                        value_99 = value_98.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = local_t2p_l7198_78e6e6fbc1_81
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
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = value_95.capacity
                                                        try:
                                                            value_95.cells.append(_Cell(value_103))
                                                            value_105 = len(value_95.cells)
                                                            value_95.capacity = value_104 if value_105 <= value_104 else max(value_105, max(1, value_104 * 2))
                                                            if value_95.capacity != value_104:
                                                                value_95.owner = object()
                                                        except (MemoryError, OverflowError):
                                                            raise PortableFault(1, None)
                                                value_93()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_106():
                                                    nonlocal local_t2p_l7196_032b168592_61, local_t2p_l7198_78e6e6fbc1_81
                                                    try:
                                                        value_107 = local_t2p_l7198_78e6e6fbc1_81
                                                        value_108 = value_107 + 1.0
                                                        local_t2p_l7198_78e6e6fbc1_81 = value_108
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_106()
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
                                value_109 = local_t2p_l7196_032b168592_61
                                value_110 = value_109 + 1.0
                                local_t2p_l7196_032b168592_61 = value_110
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
                value_111 = local_t2p_l7195_96f06ecf15_51.get()
                _roots.operands[0].append(value_111)
                return value_111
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

_linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea = False
def fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea(state, local_t2p_l7199_eb931d9f2b_0, local_t2p_l7200_e5d308daea_1, local_t2p_l7201_1dc634420e_2, local_t2p_l7202_4bb4e1a8f4_3) -> None:
    "Generated function: fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea"
    global _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_animation_css_ts_t2p_stat_2dd37720ea = True
    with state._heap.frame(state, (local_t2p_l7199_eb931d9f2b_0, local_t2p_l7200_e5d308daea_1, local_t2p_l7201_1dc634420e_2, local_t2p_l7202_4bb4e1a8f4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7201_1dc634420e_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7202_4bb4e1a8f4_3.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_7 = value_5.invoke(value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                    local_t2p_l7203_92de603d0e_7 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_9 = local_t2p_l7203_92de603d0e_7
                            value_10 = local_t2p_l7199_eb931d9f2b_0.get()
                            if value_10 is None:
                                raise PortableFault(1, None)
                            value_11 = value_10.get()
                            value_12 = (value_11._fields[3].get() if value_11._addressed & (1 << 3) else value_11._fields[3])
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_9 < value_16
                            value_18 = value_17
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_19 = local_t2p_l7199_eb931d9f2b_0.get()
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                                    if value_21 is None:
                                        raise PortableFault(1, None)
                                    value_22 = value_21.get()
                                    value_23 = local_t2p_l7203_92de603d0e_7
                                    value_24 = value_23
                                    if math.isnan(value_24):
                                        value_24 = 0
                                    elif math.isinf(value_24):
                                        value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                    else:
                                        value_24 = int(value_24)
                                    value_25 = int(value_24) & ((1 << 64) - 1)
                                    if value_25 < 0 or value_25 >= len(value_22.cells):
                                        raise PortableFault(1, None)
                                    value_26 = value_22.cells[value_25].get()
                                    local_t2p_l7204_f573cb52d3_26 = _roots.bind(_Cell(value_26))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_28 = local_t2p_l7204_f573cb52d3_26.get()
                                    if value_28 is None:
                                        raise PortableFault(1, None)
                                    value_29 = value_28.get()
                                    value_30 = (value_29._fields[0].get() if value_29._addressed & (1 << 0) else value_29._fields[0])
                                    local_t2p_l7205_5b796b286b_30 = value_30
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    local_t2p_l7206_2ccedc7685_31 = False
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_33 = local_t2p_l7205_5b796b286b_30
                                            value_34 = value_33 >= 0.0
                                            value_35 = value_34
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_35:
                                            break
                                        try:
                                            def value_36():
                                                nonlocal local_t2p_l7203_92de603d0e_7, local_t2p_l7205_5b796b286b_30, local_t2p_l7206_2ccedc7685_31
                                                with _roots.heap.statement_context:
                                                    value_37 = local_t2p_l7205_5b796b286b_30
                                                    value_38 = local_t2p_l7202_4bb4e1a8f4_3.get()
                                                    value_39 = value_37 == value_38
                                                    if value_39:
                                                        try:
                                                            local_t2p_l7206_2ccedc7685_31 = True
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
                                                    value_40 = local_t2p_l7200_e5d308daea_1.get()
                                                    _stmt_stack[-1].append(value_40)
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l7205_5b796b286b_30
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_41, value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    if value_44 is None:
                                                        raise PortableFault(1, None)
                                                    value_45 = value_44.get()
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = (value_45._fields[5].get() if value_45._addressed & (1 << 5) else value_45._fields[5])
                                                    local_t2p_l7205_5b796b286b_30 = value_46
                                            value_36()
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
                                    value_47 = local_t2p_l7206_2ccedc7685_31
                                    if value_47:
                                        def value_48():
                                            nonlocal local_t2p_l7203_92de603d0e_7, local_t2p_l7205_5b796b286b_30, local_t2p_l7206_2ccedc7685_31
                                            with _roots.heap.statement_context:
                                                try:
                                                    local_t2p_l7207_e220053686_48 = 0.0
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_50 = local_t2p_l7207_e220053686_48
                                                            value_51 = local_t2p_l7204_f573cb52d3_26.get()
                                                            if value_51 is None:
                                                                raise PortableFault(1, None)
                                                            value_52 = value_51.get()
                                                            value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                                                            if value_53 is None:
                                                                raise PortableFault(1, None)
                                                            value_54 = value_53.get()
                                                            value_55 = len(value_54.cells)
                                                            value_56 = int(value_55) & ((1 << 64) - 1)
                                                            value_57 = float(value_56)
                                                            value_58 = value_50 < value_57
                                                            value_59 = value_58
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_59:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_60 = local_t2p_l7204_f573cb52d3_26.get()
                                                                _stmt_stack[-1].append(value_60)
                                                                if value_60 is None:
                                                                    raise PortableFault(1, None)
                                                                value_61 = value_60.get()
                                                                _stmt_stack[-1].append(value_61)
                                                                value_62 = (value_61._fields[2].get() if value_61._addressed & (1 << 2) else value_61._fields[2])
                                                                _stmt_stack[-1].append(value_62)
                                                                if value_62 is None:
                                                                    raise PortableFault(1, None)
                                                                value_63 = value_62.get()
                                                                _stmt_stack[-1].append(value_63)
                                                                value_64 = local_t2p_l7207_e220053686_48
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
                                                                _stmt_stack[-1].append(value_67)
                                                                value_68 = _Cell(value_67)
                                                                _stmt_stack[-1].append(value_68)
                                                                value_69 = fn_t2p_rt_browser_animation_css_ts_retire_1_67a091ad89(state, value_68)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            try:
                                                                value_70 = local_t2p_l7207_e220053686_48
                                                                value_71 = value_70 + 1.0
                                                                local_t2p_l7207_e220053686_48 = value_71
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
                                                value_72 = None
                                                try:
                                                    value_74 = local_t2p_l7204_f573cb52d3_26.get()
                                                    _stmt_stack[-1].append(value_74)
                                                    if value_74 is None:
                                                        raise PortableFault(1, None)
                                                    value_75 = value_74.get()
                                                    _stmt_stack[-1].append(value_75)
                                                    value_73 = value_75
                                                except PortableFault as value_76:
                                                    value_72 = value_76
                                                    value_73 = None
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_77 = _Vector([], 0)
                                                        local_t2p_l7208_b426a7e4bc_77 = _roots.bind(_Cell(value_77))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_79 = _roots.keep(local_t2p_l7208_b426a7e4bc_77)
                                                    value_80 = value_79
                                                if value_72 is not None:
                                                    raise value_72
                                                value_73._cell(1).value = value_80
                                            with _roots.heap.statement_context:
                                                value_81 = None
                                                try:
                                                    value_83 = local_t2p_l7204_f573cb52d3_26.get()
                                                    _stmt_stack[-1].append(value_83)
                                                    if value_83 is None:
                                                        raise PortableFault(1, None)
                                                    value_84 = value_83.get()
                                                    _stmt_stack[-1].append(value_84)
                                                    value_82 = value_84
                                                except PortableFault as value_85:
                                                    value_81 = value_85
                                                    value_82 = None
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_86 = _Vector([], 0)
                                                        local_t2p_l7209_2ccda53f1d_86 = _roots.bind(_Cell(value_86))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_88 = _roots.keep(local_t2p_l7209_2ccda53f1d_86)
                                                    value_89 = value_88
                                                if value_81 is not None:
                                                    raise value_81
                                                value_82._cell(2).value = value_89
                                        value_48()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_90 = local_t2p_l7203_92de603d0e_7
                                value_91 = value_90 + 1.0
                                local_t2p_l7203_92de603d0e_7 = value_91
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
