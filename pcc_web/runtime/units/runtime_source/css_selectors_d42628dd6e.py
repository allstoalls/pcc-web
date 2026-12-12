# Generated Python functions and control flow; no executable IR payload.
from pcc_web.runtime import _css_access
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f733433373337333537363536393637363837343566333533343335"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_ids_23466067f6(self):
        return self._cell(0)

    @property
    def _slot_classes_7b3bb6b022(self):
        return self._cell(1)

    @property
    def _slot_types_8d8460221b(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorObser_0aadd1d6ee(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f7334333733373335333635366336353633373436663732346636323733363537323736363137343639366636653566333633313333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_known_7117fff2d0(self):
        return self._cell(0)

    @property
    def _slot_hover_7c8b29e7dc(self):
        return self._cell(1)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(2)

    @property
    def _slot_focusVisible_87d80ce457(self):
        return self._cell(3)

    @property
    def _slot_active_9687961165(self):
        return self._cell(4)

class Type_t2p_rt_css_selectors_ts_CssAttributeRead_5c93ae61dd(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f73343337333733343137343734373236393632373537343635353236353631363435663332333833323333"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_revision_2b214ddf33(self):
        return self._cell(2)

class Type_t2p_rt_css_selectors_ts_CssSelectorReads_a92d504744(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663733363536633635363337343666373237333566373437335f73343337333733353336353663363536333734366637323532363536313634373335663332333833393338"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_subject_a9491f4c1b(self):
        return self._cell(0)

    @property
    def _slot_attributes_f1b4db36f9(self):
        return self._cell(1)

def fn_t2p_rt_css_selectors_ts_cssMatchesObserv_1032a649bf(state, local_t2p_l4726_8af02f2e54_0, local_t2p_l4727_73f2625afe_1, local_t2p_l4728_4fdbf548cf_2, local_t2p_l4729_cc0ab9f29b_3, local_t2p_l4730_6f5120717c_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesObserv_1032a649bf"
    with state._heap.frame(state, (local_t2p_l4726_8af02f2e54_0, local_t2p_l4727_73f2625afe_1, local_t2p_l4728_4fdbf548cf_2, local_t2p_l4729_cc0ab9f29b_3, local_t2p_l4730_6f5120717c_4,)) as _roots:
        try:
            try:
                value_6 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                local_t2p_l4731_feb7db64f0_6 = _roots.bind(_Cell(value_6))
            finally:
                _roots.heap.poll()
            try:
                value_8 = local_t2p_l4730_6f5120717c_4.get()
                state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.value = value_8
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_9 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_11 = local_t2p_l4726_8af02f2e54_0.get()
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _roots.operands[-1].append(value_12)
                            value_13 = local_t2p_l4727_73f2625afe_1.get()
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l4728_4fdbf548cf_2.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l4729_cc0ab9f29b_3.get()
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a(state, value_12, value_14, value_16, value_18)
                            raise _Return(value_19)
                    except _Thrown as value_10:
                        raise
                except BaseException as value_10:
                    value_9 = value_10
                if not isinstance(value_9, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_9):
                            try:
                                value_20 = local_t2p_l4731_feb7db64f0_6.get()
                                state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.value = value_20
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_10:
                        value_9 = value_10
                if value_9 is not None:
                    raise value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5(state, local_t2p_l4732_9245e6a536_0, local_t2p_l4733_556c14d419_1) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5"
    with state._heap.frame(state, (local_t2p_l4732_9245e6a536_0, local_t2p_l4733_556c14d419_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4732_9245e6a536_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                value_6 = local_t2p_l4733_556c14d419_1.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = value_5 != value_8
                if value_9:
                    value_11 = local_t2p_l4732_9245e6a536_0.get()
                    _roots.operands[-1].append(value_11)
                    if value_11 is None:
                        raise PortableFault(1, None)
                    value_12 = value_11.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                    value_14 = local_t2p_l4733_556c14d419_1.get()
                    _roots.operands[-1].append(value_14)
                    if value_14 is None:
                        raise PortableFault(1, None)
                    value_15 = value_14.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                    value_17 = value_13 > value_16
                    value_10 = value_17
                else:
                    value_18 = local_t2p_l4732_9245e6a536_0.get()
                    _roots.operands[-1].append(value_18)
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    _roots.operands[-1].append(value_19)
                    value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                    value_21 = local_t2p_l4733_556c14d419_1.get()
                    _roots.operands[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = (value_22._fields[1].get() if value_22._addressed & (1 << 1) else value_22._fields[1])
                    value_24 = value_20 != value_23
                    if value_24:
                        value_26 = local_t2p_l4732_9245e6a536_0.get()
                        _roots.operands[-1].append(value_26)
                        if value_26 is None:
                            raise PortableFault(1, None)
                        value_27 = value_26.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                        value_29 = local_t2p_l4733_556c14d419_1.get()
                        _roots.operands[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                        value_32 = value_28 > value_31
                        value_25 = value_32
                    else:
                        value_33 = local_t2p_l4732_9245e6a536_0.get()
                        _roots.operands[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = (value_34._fields[2].get() if value_34._addressed & (1 << 2) else value_34._fields[2])
                        value_36 = local_t2p_l4733_556c14d419_1.get()
                        _roots.operands[-1].append(value_36)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                        value_39 = value_35 > value_38
                        value_25 = value_39
                    value_10 = value_25
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53 = False
def fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, local_t2p_l4734_5075ec64ed_0) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53"
    global _linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53, unit_73e301235121
    if not _linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53 = True
    with state._heap.lock:
        if not state._heap.force_collection:
            _bound_result = _css_access.identifier(local_t2p_l4734_5075ec64ed_0)
            if _bound_result is not None:
                state._heap.poll((state, local_t2p_l4734_5075ec64ed_0, _bound_result))
                return _bound_result
    with state._heap.frame(state, (local_t2p_l4734_5075ec64ed_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_2 = local_t2p_l4734_5075ec64ed_0.get()
                        value_3 = value_2.encode('utf-16-le')
                        def value_4(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_5 = value_4(value_3)
                        local_t2p_l4735_bd2a78f63c_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l4735_bd2a78f63c_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l4736_8b8f904f16_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4737_4a0174d965_9 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_11 = local_t2p_l4737_4a0174d965_9
                            value_12 = local_t2p_l4736_8b8f904f16_8.get()
                            if value_12 is None:
                                raise PortableFault(1, None)
                            value_13 = value_12.get()
                            value_14 = len(value_13.cells)
                            value_15 = int(value_14) & ((1 << 64) - 1)
                            value_16 = float(value_15)
                            value_17 = value_11 < value_16
                            value_18 = value_17
                        finally:
                            _roots.heap.poll()
                        if not value_18:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l4736_8b8f904f16_8.get()
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l4737_4a0174d965_9
                                value_22 = _roots.keep(value_21)
                                if math.isnan(value_22):
                                    value_22 = 0
                                elif math.isinf(value_22):
                                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                                else:
                                    value_22 = int(value_22)
                                value_23 = int(value_22) & ((1 << 64) - 1)
                                if value_23 < 0 or value_23 >= len(value_20.cells):
                                    raise PortableFault(1, None)
                                value_24 = value_20.cells[value_23].get()
                                value_25 = value_24 == 92.0
                                value_26 = value_25
                                if not value_25:
                                    value_27 = local_t2p_l4736_8b8f904f16_8.get()
                                    _roots.operands[-1].append(value_27)
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    _roots.operands[-1].append(value_28)
                                    value_29 = local_t2p_l4737_4a0174d965_9
                                    value_30 = _roots.keep(value_29)
                                    if math.isnan(value_30):
                                        value_30 = 0
                                    elif math.isinf(value_30):
                                        value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                    else:
                                        value_30 = int(value_30)
                                    value_31 = int(value_30) & ((1 << 64) - 1)
                                    if value_31 < 0 or value_31 >= len(value_28.cells):
                                        raise PortableFault(1, None)
                                    value_32 = value_28.cells[value_31].get()
                                    value_33 = value_32 == 124.0
                                    value_26 = value_33
                                if value_26:
                                    with _roots.heap.statement_context:
                                        value_34 = _Cell("t2p: escaped or namespace CSS selectors require their original matching profile")
                                        _roots.operands[-1].append(value_34)
                                        value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_34)
                                        _roots.operands[-1].append(value_35)
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_36 = local_t2p_l4737_4a0174d965_9
                                value_37 = value_36 + 1.0
                                local_t2p_l4737_4a0174d965_9 = value_37
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_38 = local_t2p_l4734_5075ec64ed_0.get()
                return value_38
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_whitespace_1664__67d4cf7a6b(state, local_t2p_l4738_14baf4bf8f_0) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_whitespace_1664__67d4cf7a6b"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l4738_14baf4bf8f_0.get()
            value_3 = value_2 == 9.0
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l4738_14baf4bf8f_0.get()
                value_6 = value_5 == 10.0
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l4738_14baf4bf8f_0.get()
                value_9 = value_8 == 12.0
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l4738_14baf4bf8f_0.get()
                value_12 = value_11 == 13.0
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l4738_14baf4bf8f_0.get()
                value_15 = value_14 == 32.0
                value_13 = value_15
            _leaf_result = value_13
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l4738_14baf4bf8f_0, _leaf_result))

def fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93(state, local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93"
    with state._heap.lock:
        if not state._heap.force_collection:
            _bound_result = _css_access.word(local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1)
            if _bound_result is not None:
                state._heap.poll((state, local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1, _bound_result))
                return _bound_result
    with state._heap.frame(state, (local_t2p_l4739_af941952d0_0, local_t2p_l4740_3d84062337_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = local_t2p_l4739_af941952d0_0.get()
                        value_4 = value_3.encode('utf-16-le')
                        def value_5(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_6 = value_5(value_4)
                        local_t2p_l4741_d1f910d251_6 = _roots.bind(_Cell(value_6))
                    finally:
                        _roots.heap.poll()
                    value_8 = _roots.keep(local_t2p_l4741_d1f910d251_6)
                    value_9 = _roots.keep(value_8)
                local_t2p_l4742_57f4cab4ff_9 = _roots.bind(_Cell(value_9))
            try:
                local_t2p_l4743_4ea4556c09_10 = 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4744_39287170c7_11 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_13 = local_t2p_l4744_39287170c7_11
                            value_14 = local_t2p_l4742_57f4cab4ff_9.get()
                            if value_14 is None:
                                raise PortableFault(1, None)
                            value_15 = value_14.get()
                            value_16 = len(value_15.cells)
                            value_17 = int(value_16) & ((1 << 64) - 1)
                            value_18 = float(value_17)
                            value_19 = value_13 <= value_18
                            value_20 = value_19
                        finally:
                            _roots.heap.poll()
                        if not value_20:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l4744_39287170c7_11
                                value_22 = local_t2p_l4742_57f4cab4ff_9.get()
                                _roots.operands[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _roots.keep(len(value_23.cells))
                                value_25 = int(value_24) & ((1 << 64) - 1)
                                value_26 = float(value_25)
                                value_27 = value_21 == value_26
                                value_28 = value_27
                                if not value_27:
                                    value_29 = local_t2p_l4742_57f4cab4ff_9.get()
                                    _roots.operands[-1].append(value_29)
                                    if value_29 is None:
                                        raise PortableFault(1, None)
                                    value_30 = value_29.get()
                                    _roots.operands[-1].append(value_30)
                                    value_31 = local_t2p_l4744_39287170c7_11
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
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = fn_t2p_rt_css_selectors_ts_whitespace_1664__67d4cf7a6b(state, value_35)
                                    value_28 = value_36
                                if value_28:
                                    with _roots.heap.statement_context:
                                        value_37 = local_t2p_l4744_39287170c7_11
                                        value_38 = local_t2p_l4743_4ea4556c09_10
                                        value_39 = value_37 > value_38
                                        value_40 = value_39
                                        if value_39:
                                            value_41 = local_t2p_l4742_57f4cab4ff_9.get()
                                            _roots.operands[-1].append(value_41)
                                            if value_41 is None:
                                                raise PortableFault(1, None)
                                            value_42 = value_41.get()
                                            _roots.operands[-1].append(value_42)
                                            value_43 = local_t2p_l4743_4ea4556c09_10
                                            value_44 = _roots.keep(value_43)
                                            if math.isnan(value_44):
                                                value_44 = 0
                                            elif math.isinf(value_44):
                                                value_44 = ((1 << 64) - 1) if value_44 > 0 else 0
                                            else:
                                                value_44 = int(value_44)
                                            value_45 = int(value_44) & ((1 << 64) - 1)
                                            value_46 = local_t2p_l4744_39287170c7_11
                                            value_47 = _roots.keep(value_46)
                                            if math.isnan(value_47):
                                                value_47 = 0
                                            elif math.isinf(value_47):
                                                value_47 = ((1 << 64) - 1) if value_47 > 0 else 0
                                            else:
                                                value_47 = int(value_47)
                                            value_48 = int(value_47) & ((1 << 64) - 1)
                                            if value_45 < 0 or value_48 < value_45 or value_48 > len(value_42.cells):
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_49 = _roots.keep(bytearray())
                                            for value_50 in range(value_45, value_48):
                                                value_51 = _roots.keep(value_42.cells[value_50].get())
                                                if not (0 <= value_51 <= 65535) or int(value_51) != value_51:
                                                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                                value_52 = _roots.keep(int(value_51))
                                                value_49.append(value_52 & 255)
                                                value_49.append(value_52 >> 8)
                                            try:
                                                value_53 = value_49.decode('utf-16-le')
                                            except UnicodeDecodeError:
                                                raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                                            value_54 = local_t2p_l4740_3d84062337_1.get()
                                            value_55 = value_53 == value_54
                                            value_40 = value_55
                                        if value_40:
                                            def value_56():
                                                nonlocal local_t2p_l4743_4ea4556c09_10, local_t2p_l4744_39287170c7_11
                                                with _roots.heap.statement_context:
                                                    raise _Return(True)
                                            value_56()
                                        else:
                                            pass
                                    try:
                                        value_57 = local_t2p_l4744_39287170c7_11
                                        value_58 = value_57 + 1.0
                                        local_t2p_l4743_4ea4556c09_10 = value_58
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
                                value_59 = local_t2p_l4744_39287170c7_11
                                value_60 = value_59 + 1.0
                                local_t2p_l4744_39287170c7_11 = value_60
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea(state, local_t2p_l4745_13d95fb8c9_0, local_t2p_l4746_219bfa7f0c_1, local_t2p_l4747_b0058b8096_2) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea"
    with state._heap.frame(state, (local_t2p_l4745_13d95fb8c9_0, local_t2p_l4746_219bfa7f0c_1, local_t2p_l4747_b0058b8096_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4747_b0058b8096_2.get()
                value_5 = value_4 == "="
                if value_5:
                    try:
                        value_6 = local_t2p_l4745_13d95fb8c9_0.get()
                        value_7 = local_t2p_l4746_219bfa7f0c_1.get()
                        value_8 = value_6 == value_7
                        return value_8
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = local_t2p_l4747_b0058b8096_2.get()
                value_10 = value_9 == "~="
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l4746_219bfa7f0c_1.get()
                        value_12 = value_11 != ""
                        value_13 = value_12
                        if value_12:
                            value_14 = local_t2p_l4745_13d95fb8c9_0.get()
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l4746_219bfa7f0c_1.get()
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93(state, value_15, value_17)
                            value_13 = value_18
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l4745_13d95fb8c9_0.get()
                        value_20 = value_19.encode('utf-16-le')
                        def value_21(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_22 = value_21(value_20)
                        local_t2p_l4748_8989ca6213_22 = _roots.bind(_Cell(value_22))
                    finally:
                        _roots.heap.poll()
                    value_24 = _roots.keep(local_t2p_l4748_8989ca6213_22)
                    value_25 = _roots.keep(value_24)
                local_t2p_l4749_823ccb07eb_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l4746_219bfa7f0c_1.get()
                        value_28 = value_27.encode('utf-16-le')
                        def value_29(raw):
                            return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                        value_30 = value_29(value_28)
                        local_t2p_l4750_6cf8e0b1fe_30 = _roots.bind(_Cell(value_30))
                    finally:
                        _roots.heap.poll()
                    value_32 = _roots.keep(local_t2p_l4750_6cf8e0b1fe_30)
                    value_33 = _roots.keep(value_32)
                local_t2p_l4751_70aa3e142a_33 = _roots.bind(_Cell(value_33))
            with _roots.heap.statement_context:
                value_35 = local_t2p_l4751_70aa3e142a_33.get()
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = _roots.keep(len(value_36.cells))
                value_38 = int(value_37) & ((1 << 64) - 1)
                value_39 = float(value_38)
                value_40 = value_39 == 0.0
                if value_40:
                    try:
                        value_41 = local_t2p_l4747_b0058b8096_2.get()
                        value_42 = value_41 == "|="
                        value_43 = value_42
                        if value_42:
                            value_44 = local_t2p_l4749_823ccb07eb_25.get()
                            if value_44 is None:
                                raise PortableFault(1, None)
                            value_45 = value_44.get()
                            value_46 = len(value_45.cells)
                            value_47 = int(value_46) & ((1 << 64) - 1)
                            value_48 = float(value_47)
                            value_49 = value_48 == 0.0
                            value_50 = value_49
                            if not value_49:
                                value_51 = local_t2p_l4749_823ccb07eb_25.get()
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                value_53 = 0.0
                                if math.isnan(value_53):
                                    value_53 = 0
                                elif math.isinf(value_53):
                                    value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                                else:
                                    value_53 = int(value_53)
                                value_54 = int(value_53) & ((1 << 64) - 1)
                                if value_54 < 0 or value_54 >= len(value_52.cells):
                                    raise PortableFault(1, None)
                                value_55 = value_52.cells[value_54].get()
                                value_56 = value_55 == 45.0
                                value_50 = value_56
                            value_43 = value_50
                        return value_43
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_57 = local_t2p_l4751_70aa3e142a_33.get()
                _roots.operands[-1].append(value_57)
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57.get()
                _roots.operands[-1].append(value_58)
                value_59 = _roots.keep(len(value_58.cells))
                value_60 = int(value_59) & ((1 << 64) - 1)
                value_61 = float(value_60)
                value_62 = local_t2p_l4749_823ccb07eb_25.get()
                _roots.operands[-1].append(value_62)
                if value_62 is None:
                    raise PortableFault(1, None)
                value_63 = value_62.get()
                _roots.operands[-1].append(value_63)
                value_64 = _roots.keep(len(value_63.cells))
                value_65 = int(value_64) & ((1 << 64) - 1)
                value_66 = float(value_65)
                value_67 = value_61 > value_66
                if value_67:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                local_t2p_l4752_48770cca22_67 = 0.0
            finally:
                _roots.heap.poll()
            try:
                value_69 = local_t2p_l4749_823ccb07eb_25.get()
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                value_71 = len(value_70.cells)
                value_72 = int(value_71) & ((1 << 64) - 1)
                value_73 = float(value_72)
                value_74 = local_t2p_l4751_70aa3e142a_33.get()
                if value_74 is None:
                    raise PortableFault(1, None)
                value_75 = value_74.get()
                value_76 = len(value_75.cells)
                value_77 = int(value_76) & ((1 << 64) - 1)
                value_78 = float(value_77)
                value_79 = value_73 - value_78
                local_t2p_l4753_3a076f504f_79 = value_79
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_81 = local_t2p_l4747_b0058b8096_2.get()
                value_82 = value_81 == "^="
                value_83 = value_82
                if not value_82:
                    value_84 = local_t2p_l4747_b0058b8096_2.get()
                    value_85 = value_84 == "|="
                    value_83 = value_85
                if value_83:
                    try:
                        local_t2p_l4753_3a076f504f_79 = 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l4747_b0058b8096_2.get()
                value_87 = value_86 == "$="
                if value_87:
                    try:
                        value_88 = local_t2p_l4753_3a076f504f_79
                        local_t2p_l4752_48770cca22_67 = value_88
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_89 = local_t2p_l4753_3a076f504f_79
                value_90 = value_89 < 0.0
                if value_90:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                try:
                    value_91 = local_t2p_l4752_48770cca22_67
                    local_t2p_l4754_480b22df04_91 = value_91
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_93 = local_t2p_l4754_480b22df04_91
                            value_94 = local_t2p_l4753_3a076f504f_79
                            value_95 = value_93 <= value_94
                            value_96 = value_95
                        finally:
                            _roots.heap.poll()
                        if not value_96:
                            break
                        try:
                            try:
                                local_t2p_l4755_7aa3432e4d_96 = True
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l4756_fbf159bf75_97 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_99 = local_t2p_l4756_fbf159bf75_97
                                            value_100 = local_t2p_l4751_70aa3e142a_33.get()
                                            if value_100 is None:
                                                raise PortableFault(1, None)
                                            value_101 = value_100.get()
                                            value_102 = len(value_101.cells)
                                            value_103 = int(value_102) & ((1 << 64) - 1)
                                            value_104 = float(value_103)
                                            value_105 = value_99 < value_104
                                            value_106 = value_105
                                        finally:
                                            _roots.heap.poll()
                                        if not value_106:
                                            break
                                        try:
                                            def value_107():
                                                nonlocal local_t2p_l4752_48770cca22_67, local_t2p_l4753_3a076f504f_79, local_t2p_l4754_480b22df04_91, local_t2p_l4755_7aa3432e4d_96, local_t2p_l4756_fbf159bf75_97
                                                with _roots.heap.statement_context:
                                                    value_108 = local_t2p_l4749_823ccb07eb_25.get()
                                                    _roots.operands[-1].append(value_108)
                                                    if value_108 is None:
                                                        raise PortableFault(1, None)
                                                    value_109 = value_108.get()
                                                    _roots.operands[-1].append(value_109)
                                                    value_110 = local_t2p_l4754_480b22df04_91
                                                    value_111 = local_t2p_l4756_fbf159bf75_97
                                                    value_112 = value_110 + value_111
                                                    value_113 = _roots.keep(value_112)
                                                    if math.isnan(value_113):
                                                        value_113 = 0
                                                    elif math.isinf(value_113):
                                                        value_113 = ((1 << 64) - 1) if value_113 > 0 else 0
                                                    else:
                                                        value_113 = int(value_113)
                                                    value_114 = int(value_113) & ((1 << 64) - 1)
                                                    if value_114 < 0 or value_114 >= len(value_109.cells):
                                                        raise PortableFault(1, None)
                                                    value_115 = value_109.cells[value_114].get()
                                                    value_116 = local_t2p_l4751_70aa3e142a_33.get()
                                                    _roots.operands[-1].append(value_116)
                                                    if value_116 is None:
                                                        raise PortableFault(1, None)
                                                    value_117 = value_116.get()
                                                    _roots.operands[-1].append(value_117)
                                                    value_118 = local_t2p_l4756_fbf159bf75_97
                                                    value_119 = _roots.keep(value_118)
                                                    if math.isnan(value_119):
                                                        value_119 = 0
                                                    elif math.isinf(value_119):
                                                        value_119 = ((1 << 64) - 1) if value_119 > 0 else 0
                                                    else:
                                                        value_119 = int(value_119)
                                                    value_120 = int(value_119) & ((1 << 64) - 1)
                                                    if value_120 < 0 or value_120 >= len(value_117.cells):
                                                        raise PortableFault(1, None)
                                                    value_121 = value_117.cells[value_120].get()
                                                    value_122 = value_115 != value_121
                                                    if value_122:
                                                        try:
                                                            local_t2p_l4755_7aa3432e4d_96 = False
                                                        finally:
                                                            _roots.heap.poll()
                                                    else:
                                                        pass
                                            value_107()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_123():
                                                nonlocal local_t2p_l4752_48770cca22_67, local_t2p_l4753_3a076f504f_79, local_t2p_l4754_480b22df04_91, local_t2p_l4755_7aa3432e4d_96, local_t2p_l4756_fbf159bf75_97
                                                try:
                                                    value_124 = local_t2p_l4756_fbf159bf75_97
                                                    value_125 = value_124 + 1.0
                                                    local_t2p_l4756_fbf159bf75_97 = value_125
                                                finally:
                                                    _roots.heap.poll()
                                            value_123()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            with _roots.heap.statement_context:
                                value_126 = local_t2p_l4755_7aa3432e4d_96
                                value_127 = value_126
                                if value_126:
                                    value_128 = local_t2p_l4747_b0058b8096_2.get()
                                    value_129 = value_128 != "|="
                                    value_130 = value_129
                                    if not value_129:
                                        value_131 = local_t2p_l4749_823ccb07eb_25.get()
                                        _roots.operands[-1].append(value_131)
                                        if value_131 is None:
                                            raise PortableFault(1, None)
                                        value_132 = value_131.get()
                                        _roots.operands[-1].append(value_132)
                                        value_133 = _roots.keep(len(value_132.cells))
                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                        value_135 = float(value_134)
                                        value_136 = local_t2p_l4751_70aa3e142a_33.get()
                                        _roots.operands[-1].append(value_136)
                                        if value_136 is None:
                                            raise PortableFault(1, None)
                                        value_137 = value_136.get()
                                        _roots.operands[-1].append(value_137)
                                        value_138 = _roots.keep(len(value_137.cells))
                                        value_139 = int(value_138) & ((1 << 64) - 1)
                                        value_140 = float(value_139)
                                        value_141 = value_135 == value_140
                                        value_130 = value_141
                                    value_142 = value_130
                                    if not value_130:
                                        value_143 = local_t2p_l4749_823ccb07eb_25.get()
                                        _roots.operands[-1].append(value_143)
                                        if value_143 is None:
                                            raise PortableFault(1, None)
                                        value_144 = value_143.get()
                                        _roots.operands[-1].append(value_144)
                                        value_145 = local_t2p_l4751_70aa3e142a_33.get()
                                        _roots.operands[-1].append(value_145)
                                        if value_145 is None:
                                            raise PortableFault(1, None)
                                        value_146 = value_145.get()
                                        _roots.operands[-1].append(value_146)
                                        value_147 = _roots.keep(len(value_146.cells))
                                        value_148 = int(value_147) & ((1 << 64) - 1)
                                        value_149 = float(value_148)
                                        value_150 = _roots.keep(value_149)
                                        if math.isnan(value_150):
                                            value_150 = 0
                                        elif math.isinf(value_150):
                                            value_150 = ((1 << 64) - 1) if value_150 > 0 else 0
                                        else:
                                            value_150 = int(value_150)
                                        value_151 = int(value_150) & ((1 << 64) - 1)
                                        if value_151 < 0 or value_151 >= len(value_144.cells):
                                            raise PortableFault(1, None)
                                        value_152 = value_144.cells[value_151].get()
                                        value_153 = value_152 == 45.0
                                        value_142 = value_153
                                    value_127 = value_142
                                if value_127:
                                    try:
                                        return True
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
                                value_154 = local_t2p_l4754_480b22df04_91
                                value_155 = value_154 + 1.0
                                local_t2p_l4754_480b22df04_91 = value_155
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b = False
def fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b(state, local_t2p_l4757_3b8aab83e2_0, local_t2p_l4758_06e522fa6f_1) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b"
    global _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b = True
    with state._heap.frame(state, (local_t2p_l4757_3b8aab83e2_0, local_t2p_l4758_06e522fa6f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4758_06e522fa6f_1.get()
                value_4 = value_3 < 0.0
                value_5 = value_4
                if not value_4:
                    value_6 = local_t2p_l4757_3b8aab83e2_0.get()
                    _roots.operands[-1].append(value_6)
                    value_7 = _Cell(value_6)
                    _roots.operands[-1].append(value_7)
                    value_8 = local_t2p_l4758_06e522fa6f_1.get()
                    value_9 = _Cell(value_8)
                    _roots.operands[-1].append(value_9)
                    value_10 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssNode_1120____e6fddd4169(state, value_7, value_9)
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    value_13 = value_12 == "null"
                    value_5 = value_13
                if value_5:
                    value_14 = ""
                else:
                    value_15 = local_t2p_l4757_3b8aab83e2_0.get()
                    _roots.operands[-1].append(value_15)
                    value_16 = _Cell(value_15)
                    _roots.operands[-1].append(value_16)
                    value_17 = local_t2p_l4758_06e522fa6f_1.get()
                    value_18 = _Cell(value_17)
                    _roots.operands[-1].append(value_18)
                    value_19 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssText_1623____14d84d6d35(state, value_16, value_18)
                    value_14 = value_19
                return value_14
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_cssWithSelectorR_e9258ff9f3(state, local_t2p_l4759_5b1593738d_0, local_t2p_l4760_d9c094409b_1) -> str:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssWithSelectorR_e9258ff9f3"
    with state._heap.frame(state, (local_t2p_l4759_5b1593738d_0, local_t2p_l4760_d9c094409b_1,)) as _roots:
        try:
            try:
                value_3 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                local_t2p_l4761_1f2975405b_3 = _roots.bind(_Cell(value_3))
            finally:
                _roots.heap.poll()
            try:
                value_5 = local_t2p_l4759_5b1593738d_0.get()
                state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.value = value_5
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_6 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_8 = local_t2p_l4760_d9c094409b_1.get()
                            _roots.operands[-1].append(value_8)
                            if value_8 is None:
                                raise PortableFault(1, None)
                            value_9 = value_8.invoke()
                            raise _Return(value_9)
                    except _Thrown as value_7:
                        raise
                except BaseException as value_7:
                    value_6 = value_7
                if not isinstance(value_6, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_6):
                            try:
                                value_10 = local_t2p_l4761_1f2975405b_3.get()
                                state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.value = value_10
                            finally:
                                _roots.heap.poll()
                    except BaseException as value_7:
                        value_6 = value_7
                if value_6 is not None:
                    raise value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4 = False
def fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, local_t2p_l4762_4204b36b28_0, local_t2p_l4763_8a36ba3496_1, local_t2p_l4764_cb65c19c18_2):
    "Generated function: fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4"
    global _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4 = True
    with state._heap.frame(state, (local_t2p_l4762_4204b36b28_0, local_t2p_l4763_8a36ba3496_1, local_t2p_l4764_cb65c19c18_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                value_7 = value_6 >= 0.0
                value_8 = value_7
                if value_7:
                    value_9 = local_t2p_l4763_8a36ba3496_1.get()
                    value_10 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                    _roots.operands[-1].append(value_10)
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                    value_13 = value_9 != value_12
                    value_8 = value_13
                if value_8:
                    try:
                        local_t2p_l4765_50a1fab8c4_13 = False
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        try:
                            local_t2p_l4766_0d75e8f860_14 = 0.0
                        finally:
                            _roots.heap.poll()
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_16 = local_t2p_l4766_0d75e8f860_14
                                    value_17 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    value_19 = (value_18._fields[1].get() if value_18._addressed & (1 << 1) else value_18._fields[1])
                                    if value_19 is None:
                                        raise PortableFault(1, None)
                                    value_20 = value_19.get()
                                    value_21 = len(value_20.cells)
                                    value_22 = int(value_21) & ((1 << 64) - 1)
                                    value_23 = float(value_22)
                                    value_24 = value_16 < value_23
                                    value_25 = value_24
                                finally:
                                    _roots.heap.poll()
                                if not value_25:
                                    break
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_26 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                                            if value_26 is None:
                                                raise PortableFault(1, None)
                                            value_27 = value_26.get()
                                            value_28 = (value_27._fields[1].get() if value_27._addressed & (1 << 1) else value_27._fields[1])
                                            if value_28 is None:
                                                raise PortableFault(1, None)
                                            value_29 = value_28.get()
                                            value_30 = local_t2p_l4766_0d75e8f860_14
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
                                            local_t2p_l4767_488ff1d5f4_33 = _roots.bind(_Cell(value_33))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_35 = local_t2p_l4767_488ff1d5f4_33.get()
                                            _roots.operands[-1].append(value_35)
                                            if value_35 is None:
                                                raise PortableFault(1, None)
                                            value_36 = value_35.get()
                                            _roots.operands[-1].append(value_36)
                                            value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                                            value_38 = local_t2p_l4763_8a36ba3496_1.get()
                                            value_39 = value_37 == value_38
                                            value_40 = value_39
                                            if value_39:
                                                value_41 = local_t2p_l4767_488ff1d5f4_33.get()
                                                _roots.operands[-1].append(value_41)
                                                if value_41 is None:
                                                    raise PortableFault(1, None)
                                                value_42 = value_41.get()
                                                _roots.operands[-1].append(value_42)
                                                value_43 = (value_42._fields[1].get() if value_42._addressed & (1 << 1) else value_42._fields[1])
                                                value_44 = local_t2p_l4764_cb65c19c18_2.get()
                                                value_45 = value_43 == value_44
                                                value_40 = value_45
                                            if value_40:
                                                def value_46():
                                                    nonlocal local_t2p_l4765_50a1fab8c4_13, local_t2p_l4766_0d75e8f860_14
                                                    try:
                                                        local_t2p_l4765_50a1fab8c4_13 = True
                                                    finally:
                                                        _roots.heap.poll()
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                value_46()
                                            else:
                                                pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    try:
                                        value_47 = local_t2p_l4766_0d75e8f860_14
                                        value_48 = value_47 + 1.0
                                        local_t2p_l4766_0d75e8f860_14 = value_48
                                    finally:
                                        _roots.heap.poll()
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                    with _roots.heap.statement_context:
                        value_49 = local_t2p_l4765_50a1fab8c4_13
                        value_50 = _roots.keep(not (value_49))
                        if value_50:
                            with _roots.heap.statement_context:
                                value_51 = state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.get()
                                _roots.operands[-1].append(value_51)
                                if value_51 is None:
                                    raise PortableFault(1, None)
                                value_52 = value_51.get()
                                _roots.operands[-1].append(value_52)
                                value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                                _roots.operands[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _roots.operands[-1].append(value_54)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l4763_8a36ba3496_1.get()
                                        value_56 = local_t2p_l4764_cb65c19c18_2.get()
                                        value_57 = local_t2p_l4762_4204b36b28_0.get()
                                        _roots.operands[-1].append(value_57)
                                        value_58 = _Cell(value_57)
                                        _roots.operands[-1].append(value_58)
                                        value_59 = local_t2p_l4763_8a36ba3496_1.get()
                                        value_60 = _Cell(value_59)
                                        _roots.operands[-1].append(value_60)
                                        value_61 = local_t2p_l4764_cb65c19c18_2.get()
                                        value_62 = _Cell(value_61)
                                        _roots.operands[-1].append(value_62)
                                        value_63 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_5247018a4a(state, value_58, value_60, value_62)
                                        value_64 = _roots.keep(Type_t2p_rt_css_selectors_ts_CssAttributeRead_5c93ae61dd(value_55, value_56, value_63))
                                        local_t2p_l4768_8517143f58_64 = _roots.bind(_Cell(value_64))
                                    value_66 = _roots.keep(local_t2p_l4768_8517143f58_64)
                                    value_67 = _roots.keep(value_66)
                                value_68 = _roots.keep(value_54.capacity)
                                try:
                                    value_54.cells.append(_Cell(value_67))
                                    value_69 = _roots.keep(len(value_54.cells))
                                    value_54.capacity = value_68 if value_69 <= value_68 else max(value_69, max(1, value_68 * 2))
                                    if value_54.capacity != value_68:
                                        value_54.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        else:
                            pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l4762_4204b36b28_0.get()
                _roots.operands[-1].append(value_70)
                value_71 = _Cell(value_70)
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l4763_8a36ba3496_1.get()
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = local_t2p_l4764_cb65c19c18_2.get()
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_4e4ae03490(state, value_71, value_73, value_75)
                _roots.operands[-1].append(value_76)
                _roots.operands[0].append(value_76)
                return value_76
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d = False
def fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d(state, local_t2p_l4769_48bb153985_0, local_t2p_l4770_d7f557a777_1, local_t2p_l4771_8eb2e40015_2, local_t2p_l4772_755024543f_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d"
    global _linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d, unit_0e067794d24b, unit_73e301235121, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d = True
    with state._heap.frame(state, (local_t2p_l4769_48bb153985_0, local_t2p_l4770_d7f557a777_1, local_t2p_l4771_8eb2e40015_2, local_t2p_l4772_755024543f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l4770_d7f557a777_1.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("name")
                _roots.operands[-1].append(value_11)
                value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_8, value_10, value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("name")
                _roots.operands[-1].append(value_14)
                value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_6, value_13, value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_16)
                local_t2p_l4773_75386a0f89_17 = value_17
            with _roots.heap.statement_context:
                value_19 = local_t2p_l4771_8eb2e40015_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l4772_755024543f_3.get()
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l4771_8eb2e40015_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l4772_755024543f_3.get()
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_24, value_26)
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = (value_28._fields[3].get() if value_28._addressed & (1 << 3) else value_28._fields[3])
                value_30 = value_29 == "http://www.w3.org/1999/xhtml"
                if value_30:
                    value_32 = local_t2p_l4773_75386a0f89_17
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_33)
                    value_31 = value_34
                else:
                    value_35 = local_t2p_l4773_75386a0f89_17
                    value_31 = value_35
                value_36 = _Cell(value_31)
                _roots.operands[-1].append(value_36)
                value_37 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_20, value_22, value_36)
                _roots.operands[-1].append(value_37)
                local_t2p_l4774_e33487242c_37 = _roots.bind(_Cell(value_37))
            with _roots.heap.statement_context:
                value_39 = local_t2p_l4774_e33487242c_37.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                value_41 = value_40 != 4
                if value_41:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = local_t2p_l4770_d7f557a777_1.get()
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell("matcher")
                _roots.operands[-1].append(value_48)
                value_49 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_45, value_47, value_48)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b(state, value_43, value_50)
                local_t2p_l4775_798cbfe53d_51 = value_51
            with _roots.heap.statement_context:
                value_53 = local_t2p_l4775_798cbfe53d_51
                value_54 = value_53 == ""
                if value_54:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_55 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = local_t2p_l4770_d7f557a777_1.get()
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell("value")
                _roots.operands[-1].append(value_59)
                value_60 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_56, value_58, value_59)
                local_t2p_l4776_d396f3a4cb_60 = value_60
            with _roots.heap.statement_context:
                value_62 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l4776_d396f3a4cb_60
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = _Cell("type")
                _roots.operands[-1].append(value_66)
                value_67 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_63, value_65, value_66)
                local_t2p_l4777_503ae664d0_67 = value_67
            with _roots.heap.statement_context:
                value_69 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = local_t2p_l4776_d396f3a4cb_60
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l4777_503ae664d0_67
                value_74 = value_73 == "String"
                if value_74:
                    value_75 = "value"
                else:
                    value_75 = "name"
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_70, value_72, value_76)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_78)
                local_t2p_l4778_4b204f269c_79 = value_79
            try:
                value_81 = local_t2p_l4774_e33487242c_37.get()
                if value_81.tag != 4:
                    raise PortableFault(1, None)
                value_82 = value_81._read(0)
                local_t2p_l4779_728625f88f_82 = value_82
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_84 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_84)
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l4769_48bb153985_0.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l4770_d7f557a777_1.get()
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell("flags")
                _roots.operands[-1].append(value_90)
                value_91 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_87, value_89, value_90)
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = fn_t2p_rt_css_selectors_ts_stringOrEmpty_26_7a9b9c801b(state, value_85, value_92)
                local_t2p_l4780_c1b2209cdb_93 = value_93
            with _roots.heap.statement_context:
                value_95 = local_t2p_l4780_c1b2209cdb_93
                value_96 = value_95 == "i"
                value_97 = value_96
                if not value_96:
                    value_98 = local_t2p_l4780_c1b2209cdb_93
                    value_99 = value_98 == "I"
                    value_97 = value_99
                if value_97:
                    with _roots.heap.statement_context:
                        value_100 = local_t2p_l4779_728625f88f_82
                        value_101 = _Cell(value_100)
                        _roots.operands[-1].append(value_101)
                        value_102 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_101)
                        local_t2p_l4779_728625f88f_82 = value_102
                    with _roots.heap.statement_context:
                        value_103 = local_t2p_l4778_4b204f269c_79
                        value_104 = _Cell(value_103)
                        _roots.operands[-1].append(value_104)
                        value_105 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_104)
                        local_t2p_l4778_4b204f269c_79 = value_105
                else:
                    with _roots.heap.statement_context:
                        value_106 = local_t2p_l4780_c1b2209cdb_93
                        value_107 = value_106 != ""
                        value_108 = value_107
                        if value_107:
                            value_109 = local_t2p_l4780_c1b2209cdb_93
                            value_110 = value_109 != "s"
                            value_108 = value_110
                        value_111 = value_108
                        if value_108:
                            value_112 = local_t2p_l4780_c1b2209cdb_93
                            value_113 = value_112 != "S"
                            value_111 = value_113
                        if value_111:
                            with _roots.heap.statement_context:
                                value_114 = _Cell("t2p: CSS attribute comparison flags require their native profile")
                                _roots.operands[-1].append(value_114)
                                value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_114)
                                _roots.operands[-1].append(value_115)
                        else:
                            pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l4775_798cbfe53d_51
                value_117 = value_116 != "="
                value_118 = value_117
                if value_117:
                    value_119 = local_t2p_l4775_798cbfe53d_51
                    value_120 = value_119 != "~="
                    value_118 = value_120
                value_121 = value_118
                if value_118:
                    value_122 = local_t2p_l4775_798cbfe53d_51
                    value_123 = value_122 != "|="
                    value_121 = value_123
                value_124 = value_121
                if value_121:
                    value_125 = local_t2p_l4775_798cbfe53d_51
                    value_126 = value_125 != "^="
                    value_124 = value_126
                value_127 = value_124
                if value_124:
                    value_128 = local_t2p_l4775_798cbfe53d_51
                    value_129 = value_128 != "$="
                    value_127 = value_129
                value_130 = value_127
                if value_127:
                    value_131 = local_t2p_l4775_798cbfe53d_51
                    value_132 = value_131 != "*="
                    value_130 = value_132
                if value_130:
                    with _roots.heap.statement_context:
                        value_133 = _Cell("t2p: unknown native CSS attribute matcher")
                        _roots.operands[-1].append(value_133)
                        value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_133)
                        _roots.operands[-1].append(value_134)
                else:
                    pass
            with _roots.heap.statement_context:
                value_135 = local_t2p_l4779_728625f88f_82
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = local_t2p_l4778_4b204f269c_79
                value_138 = _Cell(value_137)
                _roots.operands[-1].append(value_138)
                value_139 = local_t2p_l4775_798cbfe53d_51
                value_140 = _Cell(value_139)
                _roots.operands[-1].append(value_140)
                value_141 = fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea(state, value_136, value_138, value_140)
                return value_141
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f = False
def fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f(state, local_t2p_l4781_71c76fa4be_0, local_t2p_l4782_cecb2f0652_1, local_t2p_l4783_7be70a752f_2, local_t2p_l4784_342e484047_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f"
    global _linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f, unit_0e067794d24b, unit_73e301235121, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f = True
    with state._heap.frame(state, (local_t2p_l4781_71c76fa4be_0, local_t2p_l4782_cecb2f0652_1, local_t2p_l4783_7be70a752f_2, local_t2p_l4784_342e484047_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4783_7be70a752f_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4784_342e484047_3.get()
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l4785_28fd8498b8_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4781_71c76fa4be_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4782_cecb2f0652_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("type")
                _roots.operands[-1].append(value_15)
                value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_12, value_14, value_15)
                local_t2p_l4786_66378fbac0_16 = value_16
            with _roots.heap.statement_context:
                value_18 = local_t2p_l4786_66378fbac0_16
                value_19 = value_18 == "TypeSelector"
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l4781_71c76fa4be_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l4782_cecb2f0652_1.get()
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("name")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_21, value_23, value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_26)
                        local_t2p_l4787_b40804d4f5_27 = value_27
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l4787_b40804d4f5_27
                        value_30 = value_29 == "*"
                        value_31 = value_30
                        if not value_30:
                            value_32 = local_t2p_l4785_28fd8498b8_9.get()
                            _roots.operands[-1].append(value_32)
                            if value_32 is None:
                                raise PortableFault(1, None)
                            value_33 = value_32.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = (value_33._fields[2].get() if value_33._addressed & (1 << 2) else value_33._fields[2])
                            value_35 = local_t2p_l4785_28fd8498b8_9.get()
                            _roots.operands[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = (value_36._fields[3].get() if value_36._addressed & (1 << 3) else value_36._fields[3])
                            value_38 = value_37 == "http://www.w3.org/1999/xhtml"
                            if value_38:
                                value_40 = local_t2p_l4787_b40804d4f5_27
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_41)
                                value_39 = value_42
                            else:
                                value_43 = local_t2p_l4787_b40804d4f5_27
                                value_39 = value_43
                            value_44 = value_34 == value_39
                            value_31 = value_44
                        return value_31
                else:
                    pass
            with _roots.heap.statement_context:
                value_45 = local_t2p_l4786_66378fbac0_16
                value_46 = value_45 == "ClassSelector"
                value_47 = value_46
                if not value_46:
                    value_48 = local_t2p_l4786_66378fbac0_16
                    value_49 = value_48 == "IdSelector"
                    value_47 = value_49
                if value_47:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_50 = local_t2p_l4783_7be70a752f_2.get()
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _roots.operands[-1].append(value_51)
                            value_52 = local_t2p_l4784_342e484047_3.get()
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = local_t2p_l4786_66378fbac0_16
                            value_55 = value_54 == "ClassSelector"
                            if value_55:
                                value_56 = "class"
                            else:
                                value_56 = "id"
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_51, value_53, value_57)
                            _roots.operands[-1].append(value_58)
                            local_t2p_l4788_39b74a836b_58 = _roots.bind(_Cell(value_58))
                        with _roots.heap.statement_context:
                            value_60 = local_t2p_l4781_71c76fa4be_0.get()
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = local_t2p_l4782_cecb2f0652_1.get()
                            value_63 = _Cell(value_62)
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell("name")
                            _roots.operands[-1].append(value_64)
                            value_65 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_61, value_63, value_64)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = fn_t2p_rt_css_selectors_ts_identifier_1409__fb4606df53(state, value_66)
                            local_t2p_l4789_11122c4399_67 = value_67
                        with _roots.heap.statement_context:
                            value_69 = local_t2p_l4788_39b74a836b_58.get()
                            _roots.operands[-1].append(value_69)
                            value_70 = _storage._read_tag_37f69ecb266d05(value_69, _roots.operands[-1])
                            value_71 = value_70 == 4
                            value_72 = value_71
                            if value_71:
                                value_73 = local_t2p_l4786_66378fbac0_16
                                value_74 = value_73 == "ClassSelector"
                                if value_74:
                                    value_76 = local_t2p_l4788_39b74a836b_58.get()
                                    _roots.operands[-1].append(value_76)
                                    if value_76.tag != 4:
                                        raise PortableFault(1, None)
                                    value_77 = value_76._read(0)
                                    value_78 = _Cell(value_77)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = local_t2p_l4789_11122c4399_67
                                    value_80 = _Cell(value_79)
                                    _roots.operands[-1].append(value_80)
                                    value_81 = fn_t2p_rt_css_selectors_ts_word_1773____ba2cdd4f93(state, value_78, value_80)
                                    value_75 = value_81
                                else:
                                    value_82 = local_t2p_l4788_39b74a836b_58.get()
                                    _roots.operands[-1].append(value_82)
                                    if value_82.tag != 4:
                                        raise PortableFault(1, None)
                                    value_83 = value_82._read(0)
                                    value_84 = local_t2p_l4789_11122c4399_67
                                    value_85 = value_83 == value_84
                                    value_75 = value_85
                                value_72 = value_75
                            return value_72
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l4786_66378fbac0_16
                value_87 = value_86 == "AttributeSelector"
                if value_87:
                    with _roots.heap.statement_context:
                        value_88 = local_t2p_l4781_71c76fa4be_0.get()
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = local_t2p_l4782_cecb2f0652_1.get()
                        value_91 = _Cell(value_90)
                        _roots.operands[-1].append(value_91)
                        value_92 = local_t2p_l4783_7be70a752f_2.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = local_t2p_l4784_342e484047_3.get()
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = fn_t2p_rt_css_selectors_ts_attribute_3630___124f08278d(state, value_89, value_91, value_93, value_95)
                        return value_96
                else:
                    pass
            with _roots.heap.statement_context:
                value_97 = local_t2p_l4786_66378fbac0_16
                value_98 = value_97 == "PseudoElementSelector"
                if value_98:
                    with _roots.heap.statement_context:
                        value_99 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                        _roots.operands[-1].append(value_99)
                        if value_99 is None:
                            raise PortableFault(1, None)
                        value_100 = value_99.get()
                        _roots.operands[-1].append(value_100)
                        value_101 = (value_100._fields[0].get() if value_100._addressed & (1 << 0) else value_100._fields[0])
                        if value_101:
                            try:
                                return False
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_102 = _Cell("t2p: CSS pseudo-element selection requires its generated element owner")
                        _roots.operands[-1].append(value_102)
                        value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_102)
                        _roots.operands[-1].append(value_103)
                else:
                    pass
            with _roots.heap.statement_context:
                value_104 = local_t2p_l4786_66378fbac0_16
                value_105 = value_104 == "PseudoClassSelector"
                if value_105:
                    with _roots.heap.statement_context:
                        value_106 = local_t2p_l4781_71c76fa4be_0.get()
                        _roots.operands[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _roots.operands[-1].append(value_107)
                        value_108 = local_t2p_l4782_cecb2f0652_1.get()
                        value_109 = _Cell(value_108)
                        _roots.operands[-1].append(value_109)
                        value_110 = _Cell("name")
                        _roots.operands[-1].append(value_110)
                        value_111 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_107, value_109, value_110)
                        value_112 = _Cell(value_111)
                        _roots.operands[-1].append(value_112)
                        value_113 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_112)
                        local_t2p_l4790_01d43a6452_113 = value_113
                    with _roots.heap.statement_context:
                        value_115 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                        _roots.operands[-1].append(value_115)
                        if value_115 is None:
                            raise PortableFault(1, None)
                        value_116 = value_115.get()
                        _roots.operands[-1].append(value_116)
                        value_117 = (value_116._fields[0].get() if value_116._addressed & (1 << 0) else value_116._fields[0])
                        if value_117:
                            with _roots.heap.statement_context:
                                value_118 = local_t2p_l4790_01d43a6452_113
                                value_119 = value_118 == "hover"
                                if value_119:
                                    try:
                                        value_120 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_120 is None:
                                            raise PortableFault(1, None)
                                        value_121 = value_120.get()
                                        value_122 = (value_121._fields[1].get() if value_121._addressed & (1 << 1) else value_121._fields[1])
                                        local_t2p_l4791_b0cbd07318_122 = value_122
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_124 = local_t2p_l4791_b0cbd07318_122
                                                value_125 = value_124 >= 0.0
                                                value_126 = value_125
                                            finally:
                                                _roots.heap.poll()
                                            if not value_126:
                                                break
                                            try:
                                                def value_127():
                                                    nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113, local_t2p_l4791_b0cbd07318_122
                                                    with _roots.heap.statement_context:
                                                        value_128 = local_t2p_l4791_b0cbd07318_122
                                                        value_129 = local_t2p_l4784_342e484047_3.get()
                                                        value_130 = value_128 == value_129
                                                        if value_130:
                                                            with _roots.heap.statement_context:
                                                                raise _Return(True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_131 = local_t2p_l4783_7be70a752f_2.get()
                                                        _roots.operands[-1].append(value_131)
                                                        value_132 = _Cell(value_131)
                                                        _roots.operands[-1].append(value_132)
                                                        value_133 = local_t2p_l4791_b0cbd07318_122
                                                        value_134 = _Cell(value_133)
                                                        _roots.operands[-1].append(value_134)
                                                        value_135 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_132, value_134)
                                                        _roots.operands[-1].append(value_135)
                                                        if value_135 is None:
                                                            raise PortableFault(1, None)
                                                        value_136 = value_135.get()
                                                        _roots.operands[-1].append(value_136)
                                                        value_137 = (value_136._fields[5].get() if value_136._addressed & (1 << 5) else value_136._fields[5])
                                                        local_t2p_l4791_b0cbd07318_122 = value_137
                                                value_127()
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
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_138 = local_t2p_l4790_01d43a6452_113
                                value_139 = value_138 == "active"
                                if value_139:
                                    try:
                                        value_140 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_140 is None:
                                            raise PortableFault(1, None)
                                        value_141 = value_140.get()
                                        value_142 = (value_141._fields[4].get() if value_141._addressed & (1 << 4) else value_141._fields[4])
                                        value_143 = local_t2p_l4784_342e484047_3.get()
                                        value_144 = value_142 == value_143
                                        return value_144
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_145 = local_t2p_l4790_01d43a6452_113
                                value_146 = value_145 == "focus"
                                if value_146:
                                    try:
                                        value_147 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_147 is None:
                                            raise PortableFault(1, None)
                                        value_148 = value_147.get()
                                        value_149 = (value_148._fields[2].get() if value_148._addressed & (1 << 2) else value_148._fields[2])
                                        value_150 = local_t2p_l4784_342e484047_3.get()
                                        value_151 = value_149 == value_150
                                        return value_151
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_152 = local_t2p_l4790_01d43a6452_113
                                value_153 = value_152 == "focus-visible"
                                if value_153:
                                    try:
                                        value_154 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                        if value_154 is None:
                                            raise PortableFault(1, None)
                                        value_155 = value_154.get()
                                        value_156 = (value_155._fields[2].get() if value_155._addressed & (1 << 2) else value_155._fields[2])
                                        value_157 = local_t2p_l4784_342e484047_3.get()
                                        value_158 = value_156 == value_157
                                        value_159 = value_158
                                        if value_158:
                                            value_160 = state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.get()
                                            if value_160 is None:
                                                raise PortableFault(1, None)
                                            value_161 = value_160.get()
                                            value_162 = (value_161._fields[3].get() if value_161._addressed & (1 << 3) else value_161._fields[3])
                                            value_159 = value_162
                                        return value_159
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_163 = local_t2p_l4790_01d43a6452_113
                                value_164 = value_163 == "disabled"
                                value_165 = value_164
                                if not value_164:
                                    value_166 = local_t2p_l4790_01d43a6452_113
                                    value_167 = value_166 == "enabled"
                                    value_165 = value_167
                                if value_165:
                                    try:
                                        value_168 = local_t2p_l4785_28fd8498b8_9.get()
                                        if value_168 is None:
                                            raise PortableFault(1, None)
                                        value_169 = value_168.get()
                                        value_170 = (value_169._fields[2].get() if value_169._addressed & (1 << 2) else value_169._fields[2])
                                        value_171 = value_170 == "button"
                                        value_172 = value_171
                                        if not value_171:
                                            value_173 = local_t2p_l4785_28fd8498b8_9.get()
                                            if value_173 is None:
                                                raise PortableFault(1, None)
                                            value_174 = value_173.get()
                                            value_175 = (value_174._fields[2].get() if value_174._addressed & (1 << 2) else value_174._fields[2])
                                            value_176 = value_175 == "input"
                                            value_172 = value_176
                                        value_177 = value_172
                                        if not value_172:
                                            value_178 = local_t2p_l4785_28fd8498b8_9.get()
                                            if value_178 is None:
                                                raise PortableFault(1, None)
                                            value_179 = value_178.get()
                                            value_180 = (value_179._fields[2].get() if value_179._addressed & (1 << 2) else value_179._fields[2])
                                            value_181 = value_180 == "select"
                                            value_177 = value_181
                                        value_182 = value_177
                                        if not value_177:
                                            value_183 = local_t2p_l4785_28fd8498b8_9.get()
                                            if value_183 is None:
                                                raise PortableFault(1, None)
                                            value_184 = value_183.get()
                                            value_185 = (value_184._fields[2].get() if value_184._addressed & (1 << 2) else value_184._fields[2])
                                            value_186 = value_185 == "textarea"
                                            value_182 = value_186
                                        value_187 = value_182
                                        if not value_182:
                                            value_188 = local_t2p_l4785_28fd8498b8_9.get()
                                            if value_188 is None:
                                                raise PortableFault(1, None)
                                            value_189 = value_188.get()
                                            value_190 = (value_189._fields[2].get() if value_189._addressed & (1 << 2) else value_189._fields[2])
                                            value_191 = value_190 == "option"
                                            value_187 = value_191
                                        value_192 = value_187
                                        if not value_187:
                                            value_193 = local_t2p_l4785_28fd8498b8_9.get()
                                            if value_193 is None:
                                                raise PortableFault(1, None)
                                            value_194 = value_193.get()
                                            value_195 = (value_194._fields[2].get() if value_194._addressed & (1 << 2) else value_194._fields[2])
                                            value_196 = value_195 == "optgroup"
                                            value_192 = value_196
                                        value_197 = value_192
                                        if not value_192:
                                            value_198 = local_t2p_l4785_28fd8498b8_9.get()
                                            if value_198 is None:
                                                raise PortableFault(1, None)
                                            value_199 = value_198.get()
                                            value_200 = (value_199._fields[2].get() if value_199._addressed & (1 << 2) else value_199._fields[2])
                                            value_201 = value_200 == "fieldset"
                                            value_197 = value_201
                                        local_t2p_l4792_b54250eeb6_201 = value_197
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        value_203 = local_t2p_l4792_b54250eeb6_201
                                        value_204 = _roots.keep(not (value_203))
                                        if value_204:
                                            def value_205():
                                                nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113, local_t2p_l4792_b54250eeb6_201
                                                with _roots.heap.statement_context:
                                                    raise _Return(False)
                                            value_205()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_206 = local_t2p_l4783_7be70a752f_2.get()
                                        _roots.operands[-1].append(value_206)
                                        value_207 = _Cell(value_206)
                                        _roots.operands[-1].append(value_207)
                                        value_208 = local_t2p_l4784_342e484047_3.get()
                                        value_209 = _Cell(value_208)
                                        _roots.operands[-1].append(value_209)
                                        value_210 = _Cell("disabled")
                                        _roots.operands[-1].append(value_210)
                                        value_211 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_207, value_209, value_210)
                                        _roots.operands[-1].append(value_211)
                                        value_212 = value_211.tag
                                        value_213 = value_212 == 4
                                        local_t2p_l4793_540195b9e8_213 = value_213
                                    try:
                                        value_215 = local_t2p_l4785_28fd8498b8_9.get()
                                        if value_215 is None:
                                            raise PortableFault(1, None)
                                        value_216 = value_215.get()
                                        value_217 = (value_216._fields[5].get() if value_216._addressed & (1 << 5) else value_216._fields[5])
                                        local_t2p_l4794_3555f386b6_217 = value_217
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_219 = local_t2p_l4794_3555f386b6_217
                                                value_220 = value_219 >= 0.0
                                                value_221 = value_220
                                            finally:
                                                _roots.heap.poll()
                                            if not value_221:
                                                break
                                            try:
                                                def value_222():
                                                    nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113, local_t2p_l4792_b54250eeb6_201, local_t2p_l4793_540195b9e8_213, local_t2p_l4794_3555f386b6_217
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_223 = local_t2p_l4783_7be70a752f_2.get()
                                                            _roots.operands[-1].append(value_223)
                                                            value_224 = _Cell(value_223)
                                                            _roots.operands[-1].append(value_224)
                                                            value_225 = local_t2p_l4794_3555f386b6_217
                                                            value_226 = _Cell(value_225)
                                                            _roots.operands[-1].append(value_226)
                                                            value_227 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_224, value_226)
                                                            _roots.operands[-1].append(value_227)
                                                            local_t2p_l4795_1df9e3ce57_227 = _roots.bind(_Cell(value_227))
                                                        with _roots.heap.statement_context:
                                                            value_229 = local_t2p_l4795_1df9e3ce57_227.get()
                                                            _roots.operands[-1].append(value_229)
                                                            if value_229 is None:
                                                                raise PortableFault(1, None)
                                                            value_230 = value_229.get()
                                                            _roots.operands[-1].append(value_230)
                                                            value_231 = (value_230._fields[2].get() if value_230._addressed & (1 << 2) else value_230._fields[2])
                                                            value_232 = value_231 == "fieldset"
                                                            value_233 = value_232
                                                            if value_232:
                                                                value_234 = local_t2p_l4783_7be70a752f_2.get()
                                                                _roots.operands[-1].append(value_234)
                                                                value_235 = _Cell(value_234)
                                                                _roots.operands[-1].append(value_235)
                                                                value_236 = local_t2p_l4794_3555f386b6_217
                                                                value_237 = _Cell(value_236)
                                                                _roots.operands[-1].append(value_237)
                                                                value_238 = _Cell("disabled")
                                                                _roots.operands[-1].append(value_238)
                                                                value_239 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_235, value_237, value_238)
                                                                _roots.operands[-1].append(value_239)
                                                                value_240 = value_239.tag
                                                                value_241 = value_240 == 4
                                                                value_233 = value_241
                                                            if value_233:
                                                                with _roots.heap.statement_context:
                                                                    value_242 = _Cell("t2p: inherited fieldset disabled state requires its first-legend rule")
                                                                    _roots.operands[-1].append(value_242)
                                                                    value_243 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_242)
                                                                    _roots.operands[-1].append(value_243)
                                                            else:
                                                                pass
                                                        try:
                                                            value_244 = local_t2p_l4795_1df9e3ce57_227.get()
                                                            if value_244 is None:
                                                                raise PortableFault(1, None)
                                                            value_245 = value_244.get()
                                                            value_246 = (value_245._fields[5].get() if value_245._addressed & (1 << 5) else value_245._fields[5])
                                                            local_t2p_l4794_3555f386b6_217 = value_246
                                                        finally:
                                                            _roots.heap.poll()
                                                value_222()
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
                                        value_247 = local_t2p_l4790_01d43a6452_113
                                        value_248 = value_247 == "disabled"
                                        if value_248:
                                            value_250 = local_t2p_l4793_540195b9e8_213
                                            value_249 = value_250
                                        else:
                                            value_251 = local_t2p_l4793_540195b9e8_213
                                            value_252 = _roots.keep(not (value_251))
                                            value_249 = value_252
                                        return value_249
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_253 = local_t2p_l4790_01d43a6452_113
                                value_254 = value_253 == "lang"
                                if value_254:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_255 = local_t2p_l4781_71c76fa4be_0.get()
                                            _roots.operands[-1].append(value_255)
                                            value_256 = _Cell(value_255)
                                            _roots.operands[-1].append(value_256)
                                            value_257 = local_t2p_l4781_71c76fa4be_0.get()
                                            _roots.operands[-1].append(value_257)
                                            value_258 = _Cell(value_257)
                                            _roots.operands[-1].append(value_258)
                                            value_259 = local_t2p_l4782_cecb2f0652_1.get()
                                            value_260 = _Cell(value_259)
                                            _roots.operands[-1].append(value_260)
                                            value_261 = _Cell("children")
                                            _roots.operands[-1].append(value_261)
                                            value_262 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_258, value_260, value_261)
                                            value_263 = _Cell(value_262)
                                            _roots.operands[-1].append(value_263)
                                            value_264 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_256, value_263)
                                            _roots.operands[-1].append(value_264)
                                            local_t2p_l4796_3728be6f79_264 = _roots.bind(_Cell(value_264))
                                        with _roots.heap.statement_context:
                                            value_266 = local_t2p_l4796_3728be6f79_264.get()
                                            _roots.operands[-1].append(value_266)
                                            if value_266 is None:
                                                raise PortableFault(1, None)
                                            value_267 = value_266.get()
                                            _roots.operands[-1].append(value_267)
                                            value_268 = _roots.keep(len(value_267.cells))
                                            value_269 = int(value_268) & ((1 << 64) - 1)
                                            value_270 = float(value_269)
                                            value_271 = value_270 != 1.0
                                            if value_271:
                                                def value_272():
                                                    nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113
                                                    with _roots.heap.statement_context:
                                                        value_273 = _Cell("t2p: language selector lists require their native matching profile")
                                                        _roots.operands[-1].append(value_273)
                                                        value_274 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_273)
                                                        _roots.operands[-1].append(value_274)
                                                value_272()
                                            else:
                                                pass
                                        try:
                                            value_275 = local_t2p_l4796_3728be6f79_264.get()
                                            if value_275 is None:
                                                raise PortableFault(1, None)
                                            value_276 = value_275.get()
                                            value_277 = 0.0
                                            if math.isnan(value_277):
                                                value_277 = 0
                                            elif math.isinf(value_277):
                                                value_277 = ((1 << 64) - 1) if value_277 > 0 else 0
                                            else:
                                                value_277 = int(value_277)
                                            value_278 = int(value_277) & ((1 << 64) - 1)
                                            if value_278 < 0 or value_278 >= len(value_276.cells):
                                                raise PortableFault(1, None)
                                            value_279 = value_276.cells[value_278].get()
                                            local_t2p_l4797_99afa7bead_279 = value_279
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_281 = local_t2p_l4781_71c76fa4be_0.get()
                                            _roots.operands[-1].append(value_281)
                                            value_282 = _Cell(value_281)
                                            _roots.operands[-1].append(value_282)
                                            value_283 = local_t2p_l4797_99afa7bead_279
                                            value_284 = _Cell(value_283)
                                            _roots.operands[-1].append(value_284)
                                            value_285 = _Cell("type")
                                            _roots.operands[-1].append(value_285)
                                            value_286 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_282, value_284, value_285)
                                            local_t2p_l4798_6e365cd059_286 = value_286
                                        with _roots.heap.statement_context:
                                            value_288 = local_t2p_l4781_71c76fa4be_0.get()
                                            _roots.operands[-1].append(value_288)
                                            value_289 = _Cell(value_288)
                                            _roots.operands[-1].append(value_289)
                                            value_290 = local_t2p_l4797_99afa7bead_279
                                            value_291 = _Cell(value_290)
                                            _roots.operands[-1].append(value_291)
                                            value_292 = local_t2p_l4798_6e365cd059_286
                                            value_293 = value_292 == "String"
                                            if value_293:
                                                value_294 = "value"
                                            else:
                                                value_294 = "name"
                                            value_295 = _Cell(value_294)
                                            _roots.operands[-1].append(value_295)
                                            value_296 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_289, value_291, value_295)
                                            value_297 = _Cell(value_296)
                                            _roots.operands[-1].append(value_297)
                                            value_298 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_297)
                                            local_t2p_l4799_b8b7c58b81_298 = value_298
                                        try:
                                            value_300 = local_t2p_l4784_342e484047_3.get()
                                            local_t2p_l4800_b9d8fc4742_300 = value_300
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            while True:
                                                try:
                                                    value_302 = local_t2p_l4800_b9d8fc4742_300
                                                    value_303 = value_302 >= 0.0
                                                    value_304 = value_303
                                                finally:
                                                    _roots.heap.poll()
                                                if not value_304:
                                                    break
                                                try:
                                                    def value_305():
                                                        nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113, local_t2p_l4797_99afa7bead_279, local_t2p_l4798_6e365cd059_286, local_t2p_l4799_b8b7c58b81_298, local_t2p_l4800_b9d8fc4742_300
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_306 = local_t2p_l4783_7be70a752f_2.get()
                                                                _roots.operands[-1].append(value_306)
                                                                value_307 = _Cell(value_306)
                                                                _roots.operands[-1].append(value_307)
                                                                value_308 = local_t2p_l4800_b9d8fc4742_300
                                                                value_309 = _Cell(value_308)
                                                                _roots.operands[-1].append(value_309)
                                                                value_310 = _Cell("lang")
                                                                _roots.operands[-1].append(value_310)
                                                                value_311 = fn_t2p_rt_css_selectors_ts_selectorAttribut_93c4443bd4(state, value_307, value_309, value_310)
                                                                _roots.operands[-1].append(value_311)
                                                                local_t2p_l4801_7d2cc3fdf6_311 = _roots.bind(_Cell(value_311))
                                                            with _roots.heap.statement_context:
                                                                value_313 = local_t2p_l4801_7d2cc3fdf6_311.get()
                                                                _roots.operands[-1].append(value_313)
                                                                value_314 = _storage._read_tag_37f69ecb266d05(value_313, _roots.operands[-1])
                                                                value_315 = value_314 == 4
                                                                if value_315:
                                                                    with _roots.heap.statement_context:
                                                                        value_316 = local_t2p_l4801_7d2cc3fdf6_311.get()
                                                                        _roots.operands[-1].append(value_316)
                                                                        if value_316.tag != 4:
                                                                            raise PortableFault(1, None)
                                                                        value_317 = value_316._read(0)
                                                                        value_318 = _Cell(value_317)
                                                                        _roots.operands[-1].append(value_318)
                                                                        value_319 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_318)
                                                                        value_320 = _Cell(value_319)
                                                                        _roots.operands[-1].append(value_320)
                                                                        value_321 = local_t2p_l4799_b8b7c58b81_298
                                                                        value_322 = _Cell(value_321)
                                                                        _roots.operands[-1].append(value_322)
                                                                        value_323 = _Cell("|=")
                                                                        _roots.operands[-1].append(value_323)
                                                                        value_324 = fn_t2p_rt_css_selectors_ts_part_2049____af0c2ce5ea(state, value_320, value_322, value_323)
                                                                        raise _Return(value_324)
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                value_325 = local_t2p_l4783_7be70a752f_2.get()
                                                                _roots.operands[-1].append(value_325)
                                                                value_326 = _Cell(value_325)
                                                                _roots.operands[-1].append(value_326)
                                                                value_327 = local_t2p_l4800_b9d8fc4742_300
                                                                value_328 = _Cell(value_327)
                                                                _roots.operands[-1].append(value_328)
                                                                value_329 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_326, value_328)
                                                                _roots.operands[-1].append(value_329)
                                                                if value_329 is None:
                                                                    raise PortableFault(1, None)
                                                                value_330 = value_329.get()
                                                                _roots.operands[-1].append(value_330)
                                                                value_331 = (value_330._fields[5].get() if value_330._addressed & (1 << 5) else value_330._fields[5])
                                                                local_t2p_l4800_b9d8fc4742_300 = value_331
                                                    value_305()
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
                                            _roots.heap.poll()
                                else:
                                    pass
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_332 = local_t2p_l4790_01d43a6452_113
                        value_333 = value_332 == "root"
                        if value_333:
                            try:
                                value_334 = local_t2p_l4785_28fd8498b8_9.get()
                                if value_334 is None:
                                    raise PortableFault(1, None)
                                value_335 = value_334.get()
                                value_336 = (value_335._fields[5].get() if value_335._addressed & (1 << 5) else value_335._fields[5])
                                value_337 = value_336 == 0.0
                                return value_337
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_338 = local_t2p_l4790_01d43a6452_113
                        value_339 = value_338 == "empty"
                        if value_339:
                            with _roots.heap.statement_context:
                                try:
                                    local_t2p_l4802_f77a654dd1_339 = 0.0
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_341 = local_t2p_l4802_f77a654dd1_339
                                            value_342 = local_t2p_l4785_28fd8498b8_9.get()
                                            if value_342 is None:
                                                raise PortableFault(1, None)
                                            value_343 = value_342.get()
                                            value_344 = (value_343._fields[6].get() if value_343._addressed & (1 << 6) else value_343._fields[6])
                                            if value_344 is None:
                                                raise PortableFault(1, None)
                                            value_345 = value_344.get()
                                            value_346 = len(value_345.cells)
                                            value_347 = int(value_346) & ((1 << 64) - 1)
                                            value_348 = float(value_347)
                                            value_349 = value_341 < value_348
                                            value_350 = value_349
                                        finally:
                                            _roots.heap.poll()
                                        if not value_350:
                                            break
                                        try:
                                            def value_351():
                                                nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113, local_t2p_l4802_f77a654dd1_339
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_352 = local_t2p_l4783_7be70a752f_2.get()
                                                        _roots.operands[-1].append(value_352)
                                                        value_353 = _Cell(value_352)
                                                        _roots.operands[-1].append(value_353)
                                                        value_354 = local_t2p_l4785_28fd8498b8_9.get()
                                                        _roots.operands[-1].append(value_354)
                                                        if value_354 is None:
                                                            raise PortableFault(1, None)
                                                        value_355 = value_354.get()
                                                        _roots.operands[-1].append(value_355)
                                                        value_356 = (value_355._fields[6].get() if value_355._addressed & (1 << 6) else value_355._fields[6])
                                                        _roots.operands[-1].append(value_356)
                                                        if value_356 is None:
                                                            raise PortableFault(1, None)
                                                        value_357 = value_356.get()
                                                        _roots.operands[-1].append(value_357)
                                                        value_358 = local_t2p_l4802_f77a654dd1_339
                                                        value_359 = _roots.keep(value_358)
                                                        if math.isnan(value_359):
                                                            value_359 = 0
                                                        elif math.isinf(value_359):
                                                            value_359 = ((1 << 64) - 1) if value_359 > 0 else 0
                                                        else:
                                                            value_359 = int(value_359)
                                                        value_360 = int(value_359) & ((1 << 64) - 1)
                                                        if value_360 < 0 or value_360 >= len(value_357.cells):
                                                            raise PortableFault(1, None)
                                                        value_361 = value_357.cells[value_360].get()
                                                        value_362 = _Cell(value_361)
                                                        _roots.operands[-1].append(value_362)
                                                        value_363 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_353, value_362)
                                                        _roots.operands[-1].append(value_363)
                                                        local_t2p_l4803_e105046bf8_363 = _roots.bind(_Cell(value_363))
                                                    with _roots.heap.statement_context:
                                                        value_365 = local_t2p_l4803_e105046bf8_363.get()
                                                        _roots.operands[-1].append(value_365)
                                                        if value_365 is None:
                                                            raise PortableFault(1, None)
                                                        value_366 = value_365.get()
                                                        _roots.operands[-1].append(value_366)
                                                        value_367 = (value_366._fields[2].get() if value_366._addressed & (1 << 2) else value_366._fields[2])
                                                        value_368 = value_367 != ""
                                                        value_369 = value_368
                                                        if not value_368:
                                                            value_370 = local_t2p_l4803_e105046bf8_363.get()
                                                            _roots.operands[-1].append(value_370)
                                                            if value_370 is None:
                                                                raise PortableFault(1, None)
                                                            value_371 = value_370.get()
                                                            _roots.operands[-1].append(value_371)
                                                            value_372 = (value_371._fields[1].get() if value_371._addressed & (1 << 1) else value_371._fields[1])
                                                            value_373 = value_372 == "#text"
                                                            value_374 = value_373
                                                            if value_373:
                                                                value_375 = local_t2p_l4803_e105046bf8_363.get()
                                                                _roots.operands[-1].append(value_375)
                                                                if value_375 is None:
                                                                    raise PortableFault(1, None)
                                                                value_376 = value_375.get()
                                                                _roots.operands[-1].append(value_376)
                                                                value_377 = (value_376._fields[4].get() if value_376._addressed & (1 << 4) else value_376._fields[4])
                                                                value_378 = value_377 != ""
                                                                value_374 = value_378
                                                            value_369 = value_374
                                                        if value_369:
                                                            with _roots.heap.statement_context:
                                                                raise _Return(False)
                                                        else:
                                                            pass
                                            value_351()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_379():
                                                nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113, local_t2p_l4802_f77a654dd1_339
                                                try:
                                                    value_380 = local_t2p_l4802_f77a654dd1_339
                                                    value_381 = value_380 + 1.0
                                                    local_t2p_l4802_f77a654dd1_339 = value_381
                                                finally:
                                                    _roots.heap.poll()
                                            value_379()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            try:
                                return True
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_382 = local_t2p_l4790_01d43a6452_113
                        value_383 = value_382 == "not"
                        value_384 = value_383
                        if not value_383:
                            value_385 = local_t2p_l4790_01d43a6452_113
                            value_386 = value_385 == "is"
                            value_384 = value_386
                        value_387 = value_384
                        if not value_384:
                            value_388 = local_t2p_l4790_01d43a6452_113
                            value_389 = value_388 == "where"
                            value_387 = value_389
                        if value_387:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_390 = local_t2p_l4781_71c76fa4be_0.get()
                                    _roots.operands[-1].append(value_390)
                                    value_391 = _Cell(value_390)
                                    _roots.operands[-1].append(value_391)
                                    value_392 = local_t2p_l4781_71c76fa4be_0.get()
                                    _roots.operands[-1].append(value_392)
                                    value_393 = _Cell(value_392)
                                    _roots.operands[-1].append(value_393)
                                    value_394 = local_t2p_l4782_cecb2f0652_1.get()
                                    value_395 = _Cell(value_394)
                                    _roots.operands[-1].append(value_395)
                                    value_396 = _Cell("children")
                                    _roots.operands[-1].append(value_396)
                                    value_397 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_393, value_395, value_396)
                                    value_398 = _Cell(value_397)
                                    _roots.operands[-1].append(value_398)
                                    value_399 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_391, value_398)
                                    _roots.operands[-1].append(value_399)
                                    local_t2p_l4804_ad0b912b7e_399 = _roots.bind(_Cell(value_399))
                                with _roots.heap.statement_context:
                                    value_401 = local_t2p_l4804_ad0b912b7e_399.get()
                                    _roots.operands[-1].append(value_401)
                                    if value_401 is None:
                                        raise PortableFault(1, None)
                                    value_402 = value_401.get()
                                    _roots.operands[-1].append(value_402)
                                    value_403 = _roots.keep(len(value_402.cells))
                                    value_404 = int(value_403) & ((1 << 64) - 1)
                                    value_405 = float(value_404)
                                    value_406 = value_405 != 1.0
                                    value_407 = value_406
                                    if not value_406:
                                        value_408 = local_t2p_l4781_71c76fa4be_0.get()
                                        _roots.operands[-1].append(value_408)
                                        value_409 = _Cell(value_408)
                                        _roots.operands[-1].append(value_409)
                                        value_410 = local_t2p_l4804_ad0b912b7e_399.get()
                                        _roots.operands[-1].append(value_410)
                                        if value_410 is None:
                                            raise PortableFault(1, None)
                                        value_411 = value_410.get()
                                        _roots.operands[-1].append(value_411)
                                        value_412 = _roots.keep(0.0)
                                        if math.isnan(value_412):
                                            value_412 = 0
                                        elif math.isinf(value_412):
                                            value_412 = ((1 << 64) - 1) if value_412 > 0 else 0
                                        else:
                                            value_412 = int(value_412)
                                        value_413 = int(value_412) & ((1 << 64) - 1)
                                        if value_413 < 0 or value_413 >= len(value_411.cells):
                                            raise PortableFault(1, None)
                                        value_414 = value_411.cells[value_413].get()
                                        value_415 = _Cell(value_414)
                                        _roots.operands[-1].append(value_415)
                                        value_416 = _Cell("type")
                                        _roots.operands[-1].append(value_416)
                                        value_417 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_409, value_415, value_416)
                                        value_418 = value_417 != "SelectorList"
                                        value_407 = value_418
                                    if value_407:
                                        def value_419():
                                            nonlocal local_t2p_l4786_66378fbac0_16, local_t2p_l4790_01d43a6452_113
                                            with _roots.heap.statement_context:
                                                value_420 = _Cell("t2p: CSS selector function requires its original list")
                                                _roots.operands[-1].append(value_420)
                                                value_421 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_420)
                                                _roots.operands[-1].append(value_421)
                                        value_419()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_422 = local_t2p_l4781_71c76fa4be_0.get()
                                    _roots.operands[-1].append(value_422)
                                    value_423 = _Cell(value_422)
                                    _roots.operands[-1].append(value_423)
                                    value_424 = local_t2p_l4804_ad0b912b7e_399.get()
                                    _roots.operands[-1].append(value_424)
                                    if value_424 is None:
                                        raise PortableFault(1, None)
                                    value_425 = value_424.get()
                                    _roots.operands[-1].append(value_425)
                                    value_426 = _roots.keep(0.0)
                                    if math.isnan(value_426):
                                        value_426 = 0
                                    elif math.isinf(value_426):
                                        value_426 = ((1 << 64) - 1) if value_426 > 0 else 0
                                    else:
                                        value_426 = int(value_426)
                                    value_427 = int(value_426) & ((1 << 64) - 1)
                                    if value_427 < 0 or value_427 >= len(value_425.cells):
                                        raise PortableFault(1, None)
                                    value_428 = value_425.cells[value_427].get()
                                    value_429 = _Cell(value_428)
                                    _roots.operands[-1].append(value_429)
                                    value_430 = local_t2p_l4783_7be70a752f_2.get()
                                    _roots.operands[-1].append(value_430)
                                    value_431 = _Cell(value_430)
                                    _roots.operands[-1].append(value_431)
                                    value_432 = local_t2p_l4784_342e484047_3.get()
                                    value_433 = _Cell(value_432)
                                    _roots.operands[-1].append(value_433)
                                    value_434 = fn_t2p_rt_css_selectors_ts_cssMatchesList_9_f8c8983de7(state, value_423, value_429, value_431, value_433)
                                    local_t2p_l4805_dccc0e8080_434 = value_434
                                with _roots.heap.statement_context:
                                    value_436 = local_t2p_l4790_01d43a6452_113
                                    value_437 = value_436 == "not"
                                    if value_437:
                                        value_439 = local_t2p_l4805_dccc0e8080_434
                                        value_440 = _roots.keep(not (value_439))
                                        value_438 = value_440
                                    else:
                                        value_441 = local_t2p_l4805_dccc0e8080_434
                                        value_438 = value_441
                                    return value_438
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_442 = local_t2p_l4790_01d43a6452_113
                        value_443 = "t2p: CSS dynamic selector requires its original state: " + value_442
                        value_444 = _Cell(value_443)
                        _roots.operands[-1].append(value_444)
                        value_445 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_444)
                        _roots.operands[-1].append(value_445)
                else:
                    pass
            with _roots.heap.statement_context:
                value_446 = local_t2p_l4786_66378fbac0_16
                value_447 = "t2p: CSS selector syntax is not admitted: " + value_446
                value_448 = _Cell(value_447)
                _roots.operands[-1].append(value_448)
                value_449 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_448)
                _roots.operands[-1].append(value_449)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c = False
def fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c(state, local_t2p_l4806_2bee23091e_0, local_t2p_l4807_1e3c2d6e07_1) -> float:
    "Generated function: fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c"
    global _linked_fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c = True
    with state._heap.frame(state, (local_t2p_l4806_2bee23091e_0, local_t2p_l4807_1e3c2d6e07_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4806_2bee23091e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l4807_1e3c2d6e07_1.get()
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_4, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l4808_4d03ff5f86_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l4808_4d03ff5f86_7.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                value_12 = value_11 < 0.0
                if value_12:
                    try:
                        value_13 = -(1.0)
                        return value_13
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l4806_2bee23091e_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l4808_4d03ff5f86_7.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[5].get() if value_17._addressed & (1 << 5) else value_17._fields[5])
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_15, value_19)
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[6].get() if value_21._addressed & (1 << 6) else value_21._fields[6])
                _roots.operands[-1].append(value_22)
                local_t2p_l4809_ce2337ba59_22 = _roots.bind(_Cell(value_22))
            try:
                value_24 = -(1.0)
                local_t2p_l4810_888f0ee412_24 = value_24
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4811_684bcc2aea_25 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_27 = local_t2p_l4811_684bcc2aea_25
                            value_28 = local_t2p_l4809_ce2337ba59_22.get()
                            if value_28 is None:
                                raise PortableFault(1, None)
                            value_29 = value_28.get()
                            value_30 = len(value_29.cells)
                            value_31 = int(value_30) & ((1 << 64) - 1)
                            value_32 = float(value_31)
                            value_33 = value_27 < value_32
                            value_34 = value_33
                        finally:
                            _roots.heap.poll()
                        if not value_34:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_35 = local_t2p_l4809_ce2337ba59_22.get()
                                _roots.operands[-1].append(value_35)
                                if value_35 is None:
                                    raise PortableFault(1, None)
                                value_36 = value_35.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l4811_684bcc2aea_25
                                value_38 = _roots.keep(value_37)
                                if math.isnan(value_38):
                                    value_38 = 0
                                elif math.isinf(value_38):
                                    value_38 = ((1 << 64) - 1) if value_38 > 0 else 0
                                else:
                                    value_38 = int(value_38)
                                value_39 = int(value_38) & ((1 << 64) - 1)
                                if value_39 < 0 or value_39 >= len(value_36.cells):
                                    raise PortableFault(1, None)
                                value_40 = value_36.cells[value_39].get()
                                value_41 = local_t2p_l4807_1e3c2d6e07_1.get()
                                value_42 = value_40 == value_41
                                if value_42:
                                    try:
                                        value_43 = local_t2p_l4810_888f0ee412_24
                                        return value_43
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l4806_2bee23091e_0.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = local_t2p_l4809_ce2337ba59_22.get()
                                _roots.operands[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = local_t2p_l4811_684bcc2aea_25
                                value_49 = _roots.keep(value_48)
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
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_45, value_52)
                                _roots.operands[-1].append(value_53)
                                if value_53 is None:
                                    raise PortableFault(1, None)
                                value_54 = value_53.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = (value_54._fields[2].get() if value_54._addressed & (1 << 2) else value_54._fields[2])
                                value_56 = value_55 != ""
                                if value_56:
                                    try:
                                        value_57 = local_t2p_l4809_ce2337ba59_22.get()
                                        if value_57 is None:
                                            raise PortableFault(1, None)
                                        value_58 = value_57.get()
                                        value_59 = local_t2p_l4811_684bcc2aea_25
                                        value_60 = value_59
                                        if math.isnan(value_60):
                                            value_60 = 0
                                        elif math.isinf(value_60):
                                            value_60 = ((1 << 64) - 1) if value_60 > 0 else 0
                                        else:
                                            value_60 = int(value_60)
                                        value_61 = int(value_60) & ((1 << 64) - 1)
                                        if value_61 < 0 or value_61 >= len(value_58.cells):
                                            raise PortableFault(1, None)
                                        value_62 = value_58.cells[value_61].get()
                                        local_t2p_l4810_888f0ee412_24 = value_62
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
                                value_63 = local_t2p_l4811_684bcc2aea_25
                                value_64 = value_63 + 1.0
                                local_t2p_l4811_684bcc2aea_25 = value_64
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_65 = -(1.0)
                return value_65
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152 = False
def fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152(state, local_t2p_l4812_2db8a31342_0, local_t2p_l4813_582b9bc6e8_1, local_t2p_l4814_bb22a7db52_2, local_t2p_l4815_d4a7b79381_3, local_t2p_l4816_ed7eff1347_4) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152"
    global _linked_fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152, unit_0e067794d24b, unit_73e301235121, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152 = True
    with state._heap.frame(state, (local_t2p_l4812_2db8a31342_0, local_t2p_l4813_582b9bc6e8_1, local_t2p_l4814_bb22a7db52_2, local_t2p_l4815_d4a7b79381_3, local_t2p_l4816_ed7eff1347_4,)) as _roots:
        if not _roots.heap.force_collection:
            _bound_result = _css_access.match_at(state, local_t2p_l4812_2db8a31342_0, local_t2p_l4813_582b9bc6e8_1, local_t2p_l4814_bb22a7db52_2, local_t2p_l4815_d4a7b79381_3, local_t2p_l4816_ed7eff1347_4)
            if _bound_result is not None:
                _roots.heap.poll((_bound_result,))
                return _bound_result
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l4816_ed7eff1347_4.get()
                value_7 = value_6 < 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l4815_d4a7b79381_3.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _Cell(value_9)
                    _roots.operands[-1].append(value_10)
                    value_11 = local_t2p_l4816_ed7eff1347_4.get()
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_10, value_12)
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = (value_14._fields[2].get() if value_14._addressed & (1 << 2) else value_14._fields[2])
                    value_16 = value_15 == ""
                    value_8 = value_16
                if value_8:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_17 = local_t2p_l4814_bb22a7db52_2.get()
                local_t2p_l4817_3ae7236c15_17 = value_17
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l4817_3ae7236c15_17
                        value_20 = value_19 > 0.0
                        value_21 = value_20
                        if value_20:
                            value_22 = local_t2p_l4812_2db8a31342_0.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l4813_582b9bc6e8_1.get()
                            _roots.operands[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l4817_3ae7236c15_17
                            value_27 = value_26 - 1.0
                            value_28 = _roots.keep(value_27)
                            if math.isnan(value_28):
                                value_28 = 0
                            elif math.isinf(value_28):
                                value_28 = ((1 << 64) - 1) if value_28 > 0 else 0
                            else:
                                value_28 = int(value_28)
                            value_29 = int(value_28) & ((1 << 64) - 1)
                            if value_29 < 0 or value_29 >= len(value_25.cells):
                                raise PortableFault(1, None)
                            value_30 = value_25.cells[value_29].get()
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("type")
                            _roots.operands[-1].append(value_32)
                            value_33 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_23, value_31, value_32)
                            value_34 = value_33 != "Combinator"
                            value_21 = value_34
                        value_35 = value_21
                    if not value_35:
                        break
                    try:
                        try:
                            value_36 = local_t2p_l4817_3ae7236c15_17
                            value_37 = value_36 - 1.0
                            local_t2p_l4817_3ae7236c15_17 = value_37
                        finally:
                            _roots.heap.poll()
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
                try:
                    value_38 = local_t2p_l4817_3ae7236c15_17
                    local_t2p_l4818_d0089798cf_38 = value_38
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_40 = local_t2p_l4818_d0089798cf_38
                            value_41 = local_t2p_l4814_bb22a7db52_2.get()
                            value_42 = value_40 < value_41
                            value_43 = value_42
                        finally:
                            _roots.heap.poll()
                        if not value_43:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l4812_2db8a31342_0.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = local_t2p_l4813_582b9bc6e8_1.get()
                                _roots.operands[-1].append(value_46)
                                if value_46 is None:
                                    raise PortableFault(1, None)
                                value_47 = value_46.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = local_t2p_l4818_d0089798cf_38
                                value_49 = _roots.keep(value_48)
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
                                value_52 = _Cell(value_51)
                                _roots.operands[-1].append(value_52)
                                value_53 = local_t2p_l4815_d4a7b79381_3.get()
                                _roots.operands[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _roots.operands[-1].append(value_54)
                                value_55 = local_t2p_l4816_ed7eff1347_4.get()
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = fn_t2p_rt_css_selectors_ts_simple_4664____f486ea0d2f(state, value_45, value_52, value_54, value_56)
                                value_58 = _roots.keep(not (value_57))
                                if value_58:
                                    try:
                                        return False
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
                                value_59 = local_t2p_l4818_d0089798cf_38
                                value_60 = value_59 + 1.0
                                local_t2p_l4818_d0089798cf_38 = value_60
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_61 = local_t2p_l4817_3ae7236c15_17
                value_62 = value_61 == 0.0
                if value_62:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_63 = local_t2p_l4812_2db8a31342_0.get()
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l4813_582b9bc6e8_1.get()
                _roots.operands[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l4817_3ae7236c15_17
                value_68 = value_67 - 1.0
                value_69 = _roots.keep(value_68)
                if math.isnan(value_69):
                    value_69 = 0
                elif math.isinf(value_69):
                    value_69 = ((1 << 64) - 1) if value_69 > 0 else 0
                else:
                    value_69 = int(value_69)
                value_70 = int(value_69) & ((1 << 64) - 1)
                if value_70 < 0 or value_70 >= len(value_66.cells):
                    raise PortableFault(1, None)
                value_71 = value_66.cells[value_70].get()
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = _Cell("name")
                _roots.operands[-1].append(value_73)
                value_74 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_64, value_72, value_73)
                local_t2p_l4819_0d18f24284_74 = value_74
            try:
                value_76 = local_t2p_l4817_3ae7236c15_17
                value_77 = value_76 - 1.0
                local_t2p_l4820_a1b6893c76_77 = value_77
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_79 = local_t2p_l4819_0d18f24284_74
                value_80 = value_79 == ">"
                if value_80:
                    with _roots.heap.statement_context:
                        value_81 = local_t2p_l4812_2db8a31342_0.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = local_t2p_l4813_582b9bc6e8_1.get()
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = local_t2p_l4820_a1b6893c76_77
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = local_t2p_l4815_d4a7b79381_3.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = local_t2p_l4815_d4a7b79381_3.get()
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = local_t2p_l4816_ed7eff1347_4.get()
                        value_92 = _Cell(value_91)
                        _roots.operands[-1].append(value_92)
                        value_93 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_90, value_92)
                        _roots.operands[-1].append(value_93)
                        if value_93 is None:
                            raise PortableFault(1, None)
                        value_94 = value_93.get()
                        _roots.operands[-1].append(value_94)
                        value_95 = (value_94._fields[5].get() if value_94._addressed & (1 << 5) else value_94._fields[5])
                        value_96 = _Cell(value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152(state, value_82, value_84, value_86, value_88, value_96)
                        return value_97
                else:
                    pass
            with _roots.heap.statement_context:
                value_98 = local_t2p_l4819_0d18f24284_74
                value_99 = value_98 == " "
                if value_99:
                    with _roots.heap.statement_context:
                        value_100 = local_t2p_l4815_d4a7b79381_3.get()
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _roots.operands[-1].append(value_101)
                        value_102 = local_t2p_l4816_ed7eff1347_4.get()
                        value_103 = _Cell(value_102)
                        _roots.operands[-1].append(value_103)
                        value_104 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_101, value_103)
                        _roots.operands[-1].append(value_104)
                        if value_104 is None:
                            raise PortableFault(1, None)
                        value_105 = value_104.get()
                        _roots.operands[-1].append(value_105)
                        value_106 = (value_105._fields[5].get() if value_105._addressed & (1 << 5) else value_105._fields[5])
                        local_t2p_l4821_157d6fdc7d_106 = value_106
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_108 = local_t2p_l4821_157d6fdc7d_106
                                value_109 = value_108 >= 0.0
                                value_110 = value_109
                            finally:
                                _roots.heap.poll()
                            if not value_110:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_111 = local_t2p_l4812_2db8a31342_0.get()
                                    _roots.operands[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _roots.operands[-1].append(value_112)
                                    value_113 = local_t2p_l4813_582b9bc6e8_1.get()
                                    _roots.operands[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _roots.operands[-1].append(value_114)
                                    value_115 = local_t2p_l4820_a1b6893c76_77
                                    value_116 = _Cell(value_115)
                                    _roots.operands[-1].append(value_116)
                                    value_117 = local_t2p_l4815_d4a7b79381_3.get()
                                    _roots.operands[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _roots.operands[-1].append(value_118)
                                    value_119 = local_t2p_l4821_157d6fdc7d_106
                                    value_120 = _Cell(value_119)
                                    _roots.operands[-1].append(value_120)
                                    value_121 = fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152(state, value_112, value_114, value_116, value_118, value_120)
                                    if value_121:
                                        def value_122():
                                            nonlocal local_t2p_l4817_3ae7236c15_17, local_t2p_l4819_0d18f24284_74, local_t2p_l4820_a1b6893c76_77, local_t2p_l4821_157d6fdc7d_106
                                            with _roots.heap.statement_context:
                                                raise _Return(True)
                                        value_122()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_123 = local_t2p_l4815_d4a7b79381_3.get()
                                    _roots.operands[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _roots.operands[-1].append(value_124)
                                    value_125 = local_t2p_l4821_157d6fdc7d_106
                                    value_126 = _Cell(value_125)
                                    _roots.operands[-1].append(value_126)
                                    value_127 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_124, value_126)
                                    _roots.operands[-1].append(value_127)
                                    if value_127 is None:
                                        raise PortableFault(1, None)
                                    value_128 = value_127.get()
                                    _roots.operands[-1].append(value_128)
                                    value_129 = (value_128._fields[5].get() if value_128._addressed & (1 << 5) else value_128._fields[5])
                                    local_t2p_l4821_157d6fdc7d_106 = value_129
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
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_130 = local_t2p_l4819_0d18f24284_74
                value_131 = value_130 == "+"
                if value_131:
                    with _roots.heap.statement_context:
                        value_132 = local_t2p_l4812_2db8a31342_0.get()
                        _roots.operands[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _roots.operands[-1].append(value_133)
                        value_134 = local_t2p_l4813_582b9bc6e8_1.get()
                        _roots.operands[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        value_136 = local_t2p_l4820_a1b6893c76_77
                        value_137 = _Cell(value_136)
                        _roots.operands[-1].append(value_137)
                        value_138 = local_t2p_l4815_d4a7b79381_3.get()
                        _roots.operands[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _roots.operands[-1].append(value_139)
                        value_140 = local_t2p_l4815_d4a7b79381_3.get()
                        _roots.operands[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _roots.operands[-1].append(value_141)
                        value_142 = local_t2p_l4816_ed7eff1347_4.get()
                        value_143 = _Cell(value_142)
                        _roots.operands[-1].append(value_143)
                        value_144 = fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c(state, value_141, value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        value_146 = fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152(state, value_133, value_135, value_137, value_139, value_145)
                        return value_146
                else:
                    pass
            with _roots.heap.statement_context:
                value_147 = local_t2p_l4819_0d18f24284_74
                value_148 = value_147 == "~"
                if value_148:
                    with _roots.heap.statement_context:
                        value_149 = local_t2p_l4815_d4a7b79381_3.get()
                        _roots.operands[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        value_151 = local_t2p_l4816_ed7eff1347_4.get()
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c(state, value_150, value_152)
                        local_t2p_l4822_ccf346cd21_153 = value_153
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_155 = local_t2p_l4822_ccf346cd21_153
                                value_156 = value_155 >= 0.0
                                value_157 = value_156
                            finally:
                                _roots.heap.poll()
                            if not value_157:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_158 = local_t2p_l4812_2db8a31342_0.get()
                                    _roots.operands[-1].append(value_158)
                                    value_159 = _Cell(value_158)
                                    _roots.operands[-1].append(value_159)
                                    value_160 = local_t2p_l4813_582b9bc6e8_1.get()
                                    _roots.operands[-1].append(value_160)
                                    value_161 = _Cell(value_160)
                                    _roots.operands[-1].append(value_161)
                                    value_162 = local_t2p_l4820_a1b6893c76_77
                                    value_163 = _Cell(value_162)
                                    _roots.operands[-1].append(value_163)
                                    value_164 = local_t2p_l4815_d4a7b79381_3.get()
                                    _roots.operands[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _roots.operands[-1].append(value_165)
                                    value_166 = local_t2p_l4822_ccf346cd21_153
                                    value_167 = _Cell(value_166)
                                    _roots.operands[-1].append(value_167)
                                    value_168 = fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152(state, value_159, value_161, value_163, value_165, value_167)
                                    if value_168:
                                        def value_169():
                                            nonlocal local_t2p_l4817_3ae7236c15_17, local_t2p_l4819_0d18f24284_74, local_t2p_l4820_a1b6893c76_77, local_t2p_l4822_ccf346cd21_153
                                            with _roots.heap.statement_context:
                                                raise _Return(True)
                                        value_169()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_170 = local_t2p_l4815_d4a7b79381_3.get()
                                    _roots.operands[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _roots.operands[-1].append(value_171)
                                    value_172 = local_t2p_l4822_ccf346cd21_153
                                    value_173 = _Cell(value_172)
                                    _roots.operands[-1].append(value_173)
                                    value_174 = fn_t2p_rt_css_selectors_ts_previous_7924____cfe4385b9c(state, value_171, value_173)
                                    local_t2p_l4822_ccf346cd21_153 = value_174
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
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_175 = _Cell("t2p: CSS combinator requires its original protocol")
                _roots.operands[-1].append(value_175)
                value_176 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_175)
                _roots.operands[-1].append(value_176)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a = False
def fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a(state, local_t2p_l4823_be8a57f334_0, local_t2p_l4824_2a8a8acbe8_1, local_t2p_l4825_d7a7043a36_2, local_t2p_l4826_d87801554b_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a"
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a, unit_0e067794d24b, unit_73e301235121
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a = True
    with state._heap.frame(state, (local_t2p_l4823_be8a57f334_0, local_t2p_l4824_2a8a8acbe8_1, local_t2p_l4825_d7a7043a36_2, local_t2p_l4826_d87801554b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4825_d7a7043a36_2.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                value_8 = value_7 != "no-quirks"
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: CSS selector matching requires the admitted document mode")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                else:
                    pass
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4823_be8a57f334_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l4824_2a8a8acbe8_1.get()
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("type")
                _roots.operands[-1].append(value_15)
                value_16 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_12, value_14, value_15)
                value_17 = value_16 != "Selector"
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = _Cell("t2p: native CSS selector node missing")
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_18)
                        _roots.operands[-1].append(value_19)
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l4823_be8a57f334_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l4823_be8a57f334_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l4824_2a8a8acbe8_1.get()
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("children")
                _roots.operands[-1].append(value_26)
                value_27 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_23, value_25, value_26)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_21, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l4827_bf2b5fda43_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l4827_bf2b5fda43_29.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = _roots.keep(len(value_32.cells))
                value_34 = int(value_33) & ((1 << 64) - 1)
                value_35 = float(value_34)
                value_36 = value_35 != 0.0
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l4823_be8a57f334_0.get()
                    _roots.operands[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = local_t2p_l4827_bf2b5fda43_29.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = local_t2p_l4827_bf2b5fda43_29.get()
                    _roots.operands[-1].append(value_42)
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42.get()
                    _roots.operands[-1].append(value_43)
                    value_44 = _roots.keep(len(value_43.cells))
                    value_45 = int(value_44) & ((1 << 64) - 1)
                    value_46 = float(value_45)
                    value_47 = _Cell(value_46)
                    _roots.operands[-1].append(value_47)
                    value_48 = local_t2p_l4825_d7a7043a36_2.get()
                    _roots.operands[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = local_t2p_l4826_d87801554b_3.get()
                    value_51 = _Cell(value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = fn_t2p_rt_css_selectors_ts_matchAt_8254____8cd6afe152(state, value_39, value_41, value_47, value_49, value_51)
                    value_37 = value_52
                return value_37
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_f8c8983de7 = False
def fn_t2p_rt_css_selectors_ts_cssMatchesList_9_f8c8983de7(state, local_t2p_l4828_6650087d2e_0, local_t2p_l4829_b9b2a8a981_1, local_t2p_l4830_8e0f9ef2d1_2, local_t2p_l4831_9c60eab2ec_3) -> bool:
    "Generated function: fn_t2p_rt_css_selectors_ts_cssMatchesList_9_f8c8983de7"
    global _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_f8c8983de7, unit_0e067794d24b
    if not _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_f8c8983de7:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        _linked_fn_t2p_rt_css_selectors_ts_cssMatchesList_9_f8c8983de7 = True
    with state._heap.frame(state, (local_t2p_l4828_6650087d2e_0, local_t2p_l4829_b9b2a8a981_1, local_t2p_l4830_8e0f9ef2d1_2, local_t2p_l4831_9c60eab2ec_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4828_6650087d2e_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4828_6650087d2e_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l4829_b9b2a8a981_1.get()
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("children")
                _roots.operands[-1].append(value_11)
                value_12 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_8, value_10, value_11)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_6, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l4832_c9a67d6f6c_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4833_4a8c6cd359_15 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_17 = local_t2p_l4833_4a8c6cd359_15
                            value_18 = local_t2p_l4832_c9a67d6f6c_14.get()
                            if value_18 is None:
                                raise PortableFault(1, None)
                            value_19 = value_18.get()
                            value_20 = len(value_19.cells)
                            value_21 = int(value_20) & ((1 << 64) - 1)
                            value_22 = float(value_21)
                            value_23 = value_17 < value_22
                            value_24 = value_23
                        finally:
                            _roots.heap.poll()
                        if not value_24:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_25 = local_t2p_l4828_6650087d2e_0.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l4832_c9a67d6f6c_14.get()
                                _roots.operands[-1].append(value_27)
                                if value_27 is None:
                                    raise PortableFault(1, None)
                                value_28 = value_27.get()
                                _roots.operands[-1].append(value_28)
                                value_29 = local_t2p_l4833_4a8c6cd359_15
                                value_30 = _roots.keep(value_29)
                                if math.isnan(value_30):
                                    value_30 = 0
                                elif math.isinf(value_30):
                                    value_30 = ((1 << 64) - 1) if value_30 > 0 else 0
                                else:
                                    value_30 = int(value_30)
                                value_31 = int(value_30) & ((1 << 64) - 1)
                                if value_31 < 0 or value_31 >= len(value_28.cells):
                                    raise PortableFault(1, None)
                                value_32 = value_28.cells[value_31].get()
                                value_33 = _Cell(value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = local_t2p_l4830_8e0f9ef2d1_2.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l4831_9c60eab2ec_3.get()
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = fn_t2p_rt_css_selectors_ts_cssMatches_9293__60bf3cb10a(state, value_26, value_33, value_35, value_37)
                                if value_38:
                                    try:
                                        return True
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
                                value_39 = local_t2p_l4833_4a8c6cd359_15
                                value_40 = value_39 + 1.0
                                local_t2p_l4833_4a8c6cd359_15 = value_40
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2 = False
def fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2(state, local_t2p_l4834_ff776032d6_0, local_t2p_l4835_afd83efffb_1):
    "Generated function: fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2"
    global _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2, unit_0e067794d24b, unit_73e301235121, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2 = True
    with state._heap.frame(state, (local_t2p_l4834_ff776032d6_0, local_t2p_l4835_afd83efffb_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_3 = Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                        local_t2p_l4836_c15660cf55_3 = _roots.bind(_Cell(value_3))
                    finally:
                        _roots.heap.poll()
                    value_5 = _roots.keep(local_t2p_l4836_c15660cf55_3)
                    value_6 = _roots.keep(value_5)
                local_t2p_l4837_bec3546bd0_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l4834_ff776032d6_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l4834_ff776032d6_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l4835_afd83efffb_1.get()
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("children")
                _roots.operands[-1].append(value_14)
                value_15 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_11, value_13, value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_9, value_16)
                _roots.operands[-1].append(value_17)
                local_t2p_l4838_90d2ce529d_17 = _roots.bind(_Cell(value_17))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4839_e5e5aeb636_18 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_20 = local_t2p_l4839_e5e5aeb636_18
                            value_21 = local_t2p_l4838_90d2ce529d_17.get()
                            if value_21 is None:
                                raise PortableFault(1, None)
                            value_22 = value_21.get()
                            value_23 = len(value_22.cells)
                            value_24 = int(value_23) & ((1 << 64) - 1)
                            value_25 = float(value_24)
                            value_26 = value_20 < value_25
                            value_27 = value_26
                        finally:
                            _roots.heap.poll()
                        if not value_27:
                            break
                        try:
                            try:
                                value_28 = local_t2p_l4838_90d2ce529d_17.get()
                                if value_28 is None:
                                    raise PortableFault(1, None)
                                value_29 = value_28.get()
                                value_30 = local_t2p_l4839_e5e5aeb636_18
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
                                local_t2p_l4840_6ca013649a_33 = value_33
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_35 = local_t2p_l4834_ff776032d6_0.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = local_t2p_l4840_6ca013649a_33
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = _Cell("type")
                                _roots.operands[-1].append(value_39)
                                value_40 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_36, value_38, value_39)
                                local_t2p_l4841_f243451070_40 = value_40
                            with _roots.heap.statement_context:
                                value_42 = local_t2p_l4841_f243451070_40
                                value_43 = value_42 == "IdSelector"
                                if value_43:
                                    try:
                                        value_44 = None
                                        try:
                                            value_46 = local_t2p_l4837_bec3546bd0_6.get()
                                            if value_46 is None:
                                                raise PortableFault(1, None)
                                            value_47 = value_46.get()
                                            value_45 = value_47
                                        except PortableFault as value_48:
                                            value_44 = value_48
                                            value_45 = None
                                        value_49 = local_t2p_l4837_bec3546bd0_6.get()
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        value_51 = (value_50._fields[0].get() if value_50._addressed & (1 << 0) else value_50._fields[0])
                                        value_52 = value_51 + 1.0
                                        if value_44 is not None:
                                            raise value_44
                                        value_45._cell(0).value = value_52
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    with _roots.heap.statement_context:
                                        value_53 = local_t2p_l4841_f243451070_40
                                        value_54 = value_53 == "ClassSelector"
                                        value_55 = value_54
                                        if not value_54:
                                            value_56 = local_t2p_l4841_f243451070_40
                                            value_57 = value_56 == "AttributeSelector"
                                            value_55 = value_57
                                        if value_55:
                                            def value_58():
                                                nonlocal local_t2p_l4839_e5e5aeb636_18, local_t2p_l4840_6ca013649a_33, local_t2p_l4841_f243451070_40
                                                try:
                                                    value_59 = None
                                                    try:
                                                        value_61 = local_t2p_l4837_bec3546bd0_6.get()
                                                        if value_61 is None:
                                                            raise PortableFault(1, None)
                                                        value_62 = value_61.get()
                                                        value_60 = value_62
                                                    except PortableFault as value_63:
                                                        value_59 = value_63
                                                        value_60 = None
                                                    value_64 = local_t2p_l4837_bec3546bd0_6.get()
                                                    if value_64 is None:
                                                        raise PortableFault(1, None)
                                                    value_65 = value_64.get()
                                                    value_66 = (value_65._fields[1].get() if value_65._addressed & (1 << 1) else value_65._fields[1])
                                                    value_67 = value_66 + 1.0
                                                    if value_59 is not None:
                                                        raise value_59
                                                    value_60._cell(1).value = value_67
                                                finally:
                                                    _roots.heap.poll()
                                            value_58()
                                        else:
                                            def value_68():
                                                nonlocal local_t2p_l4839_e5e5aeb636_18, local_t2p_l4840_6ca013649a_33, local_t2p_l4841_f243451070_40
                                                with _roots.heap.statement_context:
                                                    value_69 = local_t2p_l4841_f243451070_40
                                                    value_70 = value_69 == "TypeSelector"
                                                    if value_70:
                                                        with _roots.heap.statement_context:
                                                            value_71 = local_t2p_l4834_ff776032d6_0.get()
                                                            _roots.operands[-1].append(value_71)
                                                            value_72 = _Cell(value_71)
                                                            _roots.operands[-1].append(value_72)
                                                            value_73 = local_t2p_l4840_6ca013649a_33
                                                            value_74 = _Cell(value_73)
                                                            _roots.operands[-1].append(value_74)
                                                            value_75 = _Cell("name")
                                                            _roots.operands[-1].append(value_75)
                                                            value_76 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_72, value_74, value_75)
                                                            value_77 = value_76 != "*"
                                                            if value_77:
                                                                try:
                                                                    value_78 = None
                                                                    try:
                                                                        value_80 = local_t2p_l4837_bec3546bd0_6.get()
                                                                        if value_80 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_81 = value_80.get()
                                                                        value_79 = value_81
                                                                    except PortableFault as value_82:
                                                                        value_78 = value_82
                                                                        value_79 = None
                                                                    value_83 = local_t2p_l4837_bec3546bd0_6.get()
                                                                    if value_83 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_84 = value_83.get()
                                                                    value_85 = (value_84._fields[2].get() if value_84._addressed & (1 << 2) else value_84._fields[2])
                                                                    value_86 = value_85 + 1.0
                                                                    if value_78 is not None:
                                                                        raise value_78
                                                                    value_79._cell(2).value = value_86
                                                                finally:
                                                                    _roots.heap.poll()
                                                            else:
                                                                pass
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            value_87 = local_t2p_l4841_f243451070_40
                                                            value_88 = value_87 == "PseudoElementSelector"
                                                            if value_88:
                                                                try:
                                                                    value_89 = None
                                                                    try:
                                                                        value_91 = local_t2p_l4837_bec3546bd0_6.get()
                                                                        if value_91 is None:
                                                                            raise PortableFault(1, None)
                                                                        value_92 = value_91.get()
                                                                        value_90 = value_92
                                                                    except PortableFault as value_93:
                                                                        value_89 = value_93
                                                                        value_90 = None
                                                                    value_94 = local_t2p_l4837_bec3546bd0_6.get()
                                                                    if value_94 is None:
                                                                        raise PortableFault(1, None)
                                                                    value_95 = value_94.get()
                                                                    value_96 = (value_95._fields[2].get() if value_95._addressed & (1 << 2) else value_95._fields[2])
                                                                    value_97 = value_96 + 1.0
                                                                    if value_89 is not None:
                                                                        raise value_89
                                                                    value_90._cell(2).value = value_97
                                                                finally:
                                                                    _roots.heap.poll()
                                                            else:
                                                                with _roots.heap.statement_context:
                                                                    value_98 = local_t2p_l4841_f243451070_40
                                                                    value_99 = value_98 == "PseudoClassSelector"
                                                                    if value_99:
                                                                        with _roots.heap.statement_context:
                                                                            value_100 = local_t2p_l4834_ff776032d6_0.get()
                                                                            _roots.operands[-1].append(value_100)
                                                                            value_101 = _Cell(value_100)
                                                                            _roots.operands[-1].append(value_101)
                                                                            value_102 = local_t2p_l4840_6ca013649a_33
                                                                            value_103 = _Cell(value_102)
                                                                            _roots.operands[-1].append(value_103)
                                                                            value_104 = _Cell("name")
                                                                            _roots.operands[-1].append(value_104)
                                                                            value_105 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_101, value_103, value_104)
                                                                            value_106 = _Cell(value_105)
                                                                            _roots.operands[-1].append(value_106)
                                                                            value_107 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_106)
                                                                            local_t2p_l4842_5606ffa0d0_107 = value_107
                                                                        with _roots.heap.statement_context:
                                                                            value_109 = local_t2p_l4842_5606ffa0d0_107
                                                                            value_110 = value_109 == "where"
                                                                            if value_110:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Continue()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_111 = local_t2p_l4842_5606ffa0d0_107
                                                                            value_112 = value_111 == "is"
                                                                            value_113 = value_112
                                                                            if not value_112:
                                                                                value_114 = local_t2p_l4842_5606ffa0d0_107
                                                                                value_115 = value_114 == "not"
                                                                                value_113 = value_115
                                                                            if value_113:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_116 = local_t2p_l4834_ff776032d6_0.get()
                                                                                        _roots.operands[-1].append(value_116)
                                                                                        value_117 = _Cell(value_116)
                                                                                        _roots.operands[-1].append(value_117)
                                                                                        value_118 = local_t2p_l4834_ff776032d6_0.get()
                                                                                        _roots.operands[-1].append(value_118)
                                                                                        value_119 = _Cell(value_118)
                                                                                        _roots.operands[-1].append(value_119)
                                                                                        value_120 = local_t2p_l4840_6ca013649a_33
                                                                                        value_121 = _Cell(value_120)
                                                                                        _roots.operands[-1].append(value_121)
                                                                                        value_122 = _Cell("children")
                                                                                        _roots.operands[-1].append(value_122)
                                                                                        value_123 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_119, value_121, value_122)
                                                                                        value_124 = _Cell(value_123)
                                                                                        _roots.operands[-1].append(value_124)
                                                                                        value_125 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_117, value_124)
                                                                                        _roots.operands[-1].append(value_125)
                                                                                        local_t2p_l4843_7c847da269_125 = _roots.bind(_Cell(value_125))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_127 = local_t2p_l4834_ff776032d6_0.get()
                                                                                        _roots.operands[-1].append(value_127)
                                                                                        value_128 = _Cell(value_127)
                                                                                        _roots.operands[-1].append(value_128)
                                                                                        value_129 = local_t2p_l4834_ff776032d6_0.get()
                                                                                        _roots.operands[-1].append(value_129)
                                                                                        value_130 = _Cell(value_129)
                                                                                        _roots.operands[-1].append(value_130)
                                                                                        value_131 = local_t2p_l4843_7c847da269_125.get()
                                                                                        _roots.operands[-1].append(value_131)
                                                                                        if value_131 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_132 = value_131.get()
                                                                                        _roots.operands[-1].append(value_132)
                                                                                        value_133 = _roots.keep(0.0)
                                                                                        if math.isnan(value_133):
                                                                                            value_133 = 0
                                                                                        elif math.isinf(value_133):
                                                                                            value_133 = ((1 << 64) - 1) if value_133 > 0 else 0
                                                                                        else:
                                                                                            value_133 = int(value_133)
                                                                                        value_134 = int(value_133) & ((1 << 64) - 1)
                                                                                        if value_134 < 0 or value_134 >= len(value_132.cells):
                                                                                            raise PortableFault(1, None)
                                                                                        value_135 = value_132.cells[value_134].get()
                                                                                        value_136 = _Cell(value_135)
                                                                                        _roots.operands[-1].append(value_136)
                                                                                        value_137 = _Cell("children")
                                                                                        _roots.operands[-1].append(value_137)
                                                                                        value_138 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_130, value_136, value_137)
                                                                                        value_139 = _Cell(value_138)
                                                                                        _roots.operands[-1].append(value_139)
                                                                                        value_140 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_128, value_139)
                                                                                        _roots.operands[-1].append(value_140)
                                                                                        local_t2p_l4844_81ac21db89_140 = _roots.bind(_Cell(value_140))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_142():
                                                                                            nonlocal local_t2p_l4839_e5e5aeb636_18, local_t2p_l4840_6ca013649a_33, local_t2p_l4841_f243451070_40, local_t2p_l4842_5606ffa0d0_107
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_143 = Type_t2p_rt_css_selectors_ts_CssWeight_545____3f1cab3f5e(0.0, 0.0, 0.0)
                                                                                                    local_t2p_l4845_2f76b3e0b9_143 = _roots.bind(_Cell(value_143))
                                                                                                finally:
                                                                                                    _roots.heap.poll()
                                                                                                value_145 = _roots.keep(local_t2p_l4845_2f76b3e0b9_143)
                                                                                                value_146 = _roots.keep(value_145)
                                                                                            return value_146
                                                                                        value_147 = _roots.keep(value_142())
                                                                                        local_t2p_l4846_2eb75fbac4_147 = _roots.bind(_Cell(value_147))
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_149():
                                                                                            nonlocal local_t2p_l4839_e5e5aeb636_18, local_t2p_l4840_6ca013649a_33, local_t2p_l4841_f243451070_40, local_t2p_l4842_5606ffa0d0_107
                                                                                            try:
                                                                                                local_t2p_l4847_cc2a9b0733_149 = 0.0
                                                                                            finally:
                                                                                                _roots.heap.poll()
                                                                                            with _roots.heap.statement_context:
                                                                                                while True:
                                                                                                    try:
                                                                                                        value_151 = local_t2p_l4847_cc2a9b0733_149
                                                                                                        value_152 = local_t2p_l4844_81ac21db89_140.get()
                                                                                                        if value_152 is None:
                                                                                                            raise PortableFault(1, None)
                                                                                                        value_153 = value_152.get()
                                                                                                        value_154 = len(value_153.cells)
                                                                                                        value_155 = int(value_154) & ((1 << 64) - 1)
                                                                                                        value_156 = float(value_155)
                                                                                                        value_157 = value_151 < value_156
                                                                                                        value_158 = value_157
                                                                                                    finally:
                                                                                                        _roots.heap.poll()
                                                                                                    if not value_158:
                                                                                                        break
                                                                                                    try:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_159 = local_t2p_l4834_ff776032d6_0.get()
                                                                                                                _roots.operands[-1].append(value_159)
                                                                                                                value_160 = _Cell(value_159)
                                                                                                                _roots.operands[-1].append(value_160)
                                                                                                                value_161 = local_t2p_l4844_81ac21db89_140.get()
                                                                                                                _roots.operands[-1].append(value_161)
                                                                                                                if value_161 is None:
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_162 = value_161.get()
                                                                                                                _roots.operands[-1].append(value_162)
                                                                                                                value_163 = local_t2p_l4847_cc2a9b0733_149
                                                                                                                value_164 = _roots.keep(value_163)
                                                                                                                if math.isnan(value_164):
                                                                                                                    value_164 = 0
                                                                                                                elif math.isinf(value_164):
                                                                                                                    value_164 = ((1 << 64) - 1) if value_164 > 0 else 0
                                                                                                                else:
                                                                                                                    value_164 = int(value_164)
                                                                                                                value_165 = int(value_164) & ((1 << 64) - 1)
                                                                                                                if value_165 < 0 or value_165 >= len(value_162.cells):
                                                                                                                    raise PortableFault(1, None)
                                                                                                                value_166 = value_162.cells[value_165].get()
                                                                                                                value_167 = _Cell(value_166)
                                                                                                                _roots.operands[-1].append(value_167)
                                                                                                                value_168 = fn_t2p_rt_css_selectors_ts_cssSpecificity_1_5c0521b4c2(state, value_160, value_167)
                                                                                                                _roots.operands[-1].append(value_168)
                                                                                                                local_t2p_l4848_7e4efc549c_168 = _roots.bind(_Cell(value_168))
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_170 = local_t2p_l4848_7e4efc549c_168.get()
                                                                                                                _roots.operands[-1].append(value_170)
                                                                                                                value_171 = _Cell(value_170)
                                                                                                                _roots.operands[-1].append(value_171)
                                                                                                                value_172 = local_t2p_l4846_2eb75fbac4_147.get()
                                                                                                                _roots.operands[-1].append(value_172)
                                                                                                                value_173 = _Cell(value_172)
                                                                                                                _roots.operands[-1].append(value_173)
                                                                                                                value_174 = fn_t2p_rt_css_selectors_ts_cssWeightGreater_b7b2f6e7b5(state, value_171, value_173)
                                                                                                                if value_174:
                                                                                                                    try:
                                                                                                                        value_175 = local_t2p_l4848_7e4efc549c_168.get()
                                                                                                                        local_t2p_l4846_2eb75fbac4_147.value = value_175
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
                                                                                                            value_176 = local_t2p_l4847_cc2a9b0733_149
                                                                                                            value_177 = value_176 + 1.0
                                                                                                            local_t2p_l4847_cc2a9b0733_149 = value_177
                                                                                                        finally:
                                                                                                            _roots.heap.poll()
                                                                                                    except _Continue:
                                                                                                        continue
                                                                                                    except _Break:
                                                                                                        break
                                                                                        value_149()
                                                                                    try:
                                                                                        value_178 = None
                                                                                        try:
                                                                                            value_180 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                            if value_180 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_181 = value_180.get()
                                                                                            value_179 = value_181
                                                                                        except PortableFault as value_182:
                                                                                            value_178 = value_182
                                                                                            value_179 = None
                                                                                        value_183 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                        if value_183 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_184 = value_183.get()
                                                                                        value_185 = (value_184._fields[0].get() if value_184._addressed & (1 << 0) else value_184._fields[0])
                                                                                        value_186 = local_t2p_l4846_2eb75fbac4_147.get()
                                                                                        if value_186 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_187 = value_186.get()
                                                                                        value_188 = (value_187._fields[0].get() if value_187._addressed & (1 << 0) else value_187._fields[0])
                                                                                        value_189 = value_185 + value_188
                                                                                        if value_178 is not None:
                                                                                            raise value_178
                                                                                        value_179._cell(0).value = value_189
                                                                                    finally:
                                                                                        _roots.heap.poll()
                                                                                    try:
                                                                                        value_190 = None
                                                                                        try:
                                                                                            value_192 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                            if value_192 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_193 = value_192.get()
                                                                                            value_191 = value_193
                                                                                        except PortableFault as value_194:
                                                                                            value_190 = value_194
                                                                                            value_191 = None
                                                                                        value_195 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                        if value_195 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_196 = value_195.get()
                                                                                        value_197 = (value_196._fields[1].get() if value_196._addressed & (1 << 1) else value_196._fields[1])
                                                                                        value_198 = local_t2p_l4846_2eb75fbac4_147.get()
                                                                                        if value_198 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_199 = value_198.get()
                                                                                        value_200 = (value_199._fields[1].get() if value_199._addressed & (1 << 1) else value_199._fields[1])
                                                                                        value_201 = value_197 + value_200
                                                                                        if value_190 is not None:
                                                                                            raise value_190
                                                                                        value_191._cell(1).value = value_201
                                                                                    finally:
                                                                                        _roots.heap.poll()
                                                                                    try:
                                                                                        value_202 = None
                                                                                        try:
                                                                                            value_204 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                            if value_204 is None:
                                                                                                raise PortableFault(1, None)
                                                                                            value_205 = value_204.get()
                                                                                            value_203 = value_205
                                                                                        except PortableFault as value_206:
                                                                                            value_202 = value_206
                                                                                            value_203 = None
                                                                                        value_207 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                        if value_207 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_208 = value_207.get()
                                                                                        value_209 = (value_208._fields[2].get() if value_208._addressed & (1 << 2) else value_208._fields[2])
                                                                                        value_210 = local_t2p_l4846_2eb75fbac4_147.get()
                                                                                        if value_210 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_211 = value_210.get()
                                                                                        value_212 = (value_211._fields[2].get() if value_211._addressed & (1 << 2) else value_211._fields[2])
                                                                                        value_213 = value_209 + value_212
                                                                                        if value_202 is not None:
                                                                                            raise value_202
                                                                                        value_203._cell(2).value = value_213
                                                                                    finally:
                                                                                        _roots.heap.poll()
                                                                            else:
                                                                                try:
                                                                                    value_214 = None
                                                                                    try:
                                                                                        value_216 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                        if value_216 is None:
                                                                                            raise PortableFault(1, None)
                                                                                        value_217 = value_216.get()
                                                                                        value_215 = value_217
                                                                                    except PortableFault as value_218:
                                                                                        value_214 = value_218
                                                                                        value_215 = None
                                                                                    value_219 = local_t2p_l4837_bec3546bd0_6.get()
                                                                                    if value_219 is None:
                                                                                        raise PortableFault(1, None)
                                                                                    value_220 = value_219.get()
                                                                                    value_221 = (value_220._fields[1].get() if value_220._addressed & (1 << 1) else value_220._fields[1])
                                                                                    value_222 = value_221 + 1.0
                                                                                    if value_214 is not None:
                                                                                        raise value_214
                                                                                    value_215._cell(1).value = value_222
                                                                                finally:
                                                                                    _roots.heap.poll()
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_223 = local_t2p_l4841_f243451070_40
                                                                            value_224 = value_223 != "Combinator"
                                                                            if value_224:
                                                                                with _roots.heap.statement_context:
                                                                                    value_225 = _Cell("t2p: CSS specificity syntax requires admission")
                                                                                    _roots.operands[-1].append(value_225)
                                                                                    value_226 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_225)
                                                                                    _roots.operands[-1].append(value_226)
                                                                            else:
                                                                                pass
                                            value_68()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_227 = local_t2p_l4839_e5e5aeb636_18
                                value_228 = value_227 + 1.0
                                local_t2p_l4839_e5e5aeb636_18 = value_228
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_229 = local_t2p_l4837_bec3546bd0_6.get()
                _roots.operands[0].append(value_229)
                return value_229
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_observation_717__a75d63f533(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_observation_717__a75d63f533"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = -(1.0)
                        value_2 = -(1.0)
                        value_3 = -(1.0)
                        value_4 = Type_t2p_rt_css_selectors_ts_CssSelectorObser_0aadd1d6ee(False, value_1, value_2, False, value_3)
                        local_t2p_l45811_f3d32e035c_4 = _roots.bind(_Cell(value_4))
                    finally:
                        _roots.heap.poll()
                    value_6 = _roots.keep(local_t2p_l45811_f3d32e035c_4)
                    value_7 = _roots.keep(value_6)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_reads_2966___ini_3e0c0a1b12(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_reads_2966___ini_3e0c0a1b12"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _roots.keep(-(1.0))
                        with _roots.heap.scope_context:
                            try:
                                value_2 = _Vector([], 0)
                                local_t2p_l45812_501b7a5440_2 = _roots.bind(_Cell(value_2))
                            finally:
                                _roots.heap.poll()
                            value_4 = _roots.keep(local_t2p_l45812_501b7a5440_2)
                            value_5 = _roots.keep(value_4)
                        value_6 = _roots.keep(Type_t2p_rt_css_selectors_ts_CssSelectorReads_a92d504744(value_1, value_5))
                        local_t2p_l45813_e482f215be_6 = _roots.bind(_Cell(value_6))
                    value_8 = _roots.keep(local_t2p_l45813_e482f215be_6)
                    value_9 = _roots.keep(value_8)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_7ff8a34d20(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_7ff8a34d20"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_css_selectors_ts_observation_717__a75d63f533(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_ad7104dfca(state):
    "Generated function: fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_ad7104dfca"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_css_selectors_ts_reads_2966___ini_3e0c0a1b12(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
