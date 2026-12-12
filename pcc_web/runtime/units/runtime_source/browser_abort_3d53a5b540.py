# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_abort_ts_AbortBinding_656_acec24833f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f733431363236663732373434323639366536343639366536373566333633353336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(0)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(1)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(2)

    @property
    def _slot_capture_460ee6aa3a(self):
        return self._cell(3)

class Type_t2p_rt_browser_abort_ts_Signal_785____a6852ba203(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f733533363936373665363136633566333733383335"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(1)

    @property
    def _slot_aborted_a2d1c681df(self):
        return self._cell(2)

    @property
    def _slot_reason_8fcfccf675(self):
        return self._cell(3)

    @property
    def _slot_bindings_1f7378b5c1(self):
        return self._cell(4)

    @property
    def _slot_handler_3128389bb1(self):
        return self._cell(5)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(6)

class Type_t2p_rt_browser_abort_ts_Controller_946___3c2fd40034(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f7334333666366537343732366636633663363537323566333933343336"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_signal_d041924c15(self):
        return self._cell(1)

class Type_t2p_rt_browser_abort_ts_JsBrowserAbort_1_d11aa36e41(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636323732366637373733363537323566363136323666373237343566373437335f733461373334323732366637373733363537323431363236663732373435663331333033323332"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(0)

    @property
    def _slot_controllers_9813899269(self):
        return self._cell(1)

    @property
    def _slot_signals_c1d2c1df9e(self):
        return self._cell(2)

_linked_fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733 = False
def fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733(state, local_t2p_l4400_f45c5dbc9a_0, local_t2p_l4401_57c725273b_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733"
    global _linked_fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733 = True
    with state._heap.frame(state, (local_t2p_l4400_f45c5dbc9a_0, local_t2p_l4401_57c725273b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4402_077efa9bba_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l4402_077efa9bba_2
                            value_5 = local_t2p_l4400_f45c5dbc9a_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[2].get() if value_6._addressed & (1 << 2) else value_6._fields[2])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l4401_57c725273b_1.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = local_t2p_l4400_f45c5dbc9a_0.get()
                                _roots.operands[-1].append(value_17)
                                if value_17 is None:
                                    raise PortableFault(1, None)
                                value_18 = value_17.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                                _roots.operands[-1].append(value_19)
                                if value_19 is None:
                                    raise PortableFault(1, None)
                                value_20 = value_19.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l4402_077efa9bba_2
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
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_16, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l4400_f45c5dbc9a_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l4402_077efa9bba_2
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
                                        _roots.operands[0].append(value_37)
                                        return value_37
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
                                value_38 = local_t2p_l4402_077efa9bba_2
                                value_39 = value_38 + 1.0
                                local_t2p_l4402_077efa9bba_2 = value_39
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_40 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_40)
                _roots.operands[-1].append(value_41)
            try:
                value_42 = local_t2p_l4400_f45c5dbc9a_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[2].get() if value_43._addressed & (1 << 2) else value_43._fields[2])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee = False
def fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee(state, local_t2p_l4403_74a76124b8_0, local_t2p_l4404_ab29c744fa_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee"
    global _linked_fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee = True
    with state._heap.frame(state, (local_t2p_l4403_74a76124b8_0, local_t2p_l4404_ab29c744fa_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4405_75c0f6c74e_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l4405_75c0f6c74e_2
                            value_5 = local_t2p_l4403_74a76124b8_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = (value_6._fields[1].get() if value_6._addressed & (1 << 1) else value_6._fields[1])
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_4 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l4404_ab29c744fa_1.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = local_t2p_l4403_74a76124b8_0.get()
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
                                value_21 = local_t2p_l4405_75c0f6c74e_2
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
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                                _roots.operands[-1].append(value_26)
                                value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_16, value_28)
                                if value_29:
                                    try:
                                        value_30 = local_t2p_l4403_74a76124b8_0.get()
                                        if value_30 is None:
                                            raise PortableFault(1, None)
                                        value_31 = value_30.get()
                                        value_32 = (value_31._fields[1].get() if value_31._addressed & (1 << 1) else value_31._fields[1])
                                        if value_32 is None:
                                            raise PortableFault(1, None)
                                        value_33 = value_32.get()
                                        value_34 = local_t2p_l4405_75c0f6c74e_2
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
                                        _roots.operands[0].append(value_37)
                                        return value_37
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
                                value_38 = local_t2p_l4405_75c0f6c74e_2
                                value_39 = value_38 + 1.0
                                local_t2p_l4405_75c0f6c74e_2 = value_39
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_40 = _Cell("Illegal invocation")
                _roots.operands[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_40)
                _roots.operands[-1].append(value_41)
            try:
                value_42 = local_t2p_l4403_74a76124b8_0.get()
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                value_44 = (value_43._fields[1].get() if value_43._addressed & (1 << 1) else value_43._fields[1])
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.get()
                value_46 = 0.0
                if math.isnan(value_46):
                    value_46 = 0
                elif math.isinf(value_46):
                    value_46 = ((1 << 64) - 1) if value_46 > 0 else 0
                else:
                    value_46 = int(value_46)
                value_47 = int(value_46) & ((1 << 64) - 1)
                if value_47 < 0 or value_47 >= len(value_45.cells):
                    raise PortableFault(1, None)
                value_48 = value_45.cells[value_47].get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37 = False
def fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37(state, local_t2p_l4406_26619f6434_0):
    "Generated function: fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37"
    global _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37, unit_232313f05355, unit_51fda80c043a, unit_557cc4ea44b0, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37 = True
    with state._heap.frame(state, (local_t2p_l4406_26619f6434_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l4406_26619f6434_0.get()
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
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("AbortSignal")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_7, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(0, [])
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_newObject_14101____d2f6e7a1d9(state, value_11, value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectValue_13503____57743f0b74(state, value_15)
                _roots.operands[-1].append(value_16)
                local_t2p_l4407_579d757210_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l4406_26619f6434_0.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l4407_579d757210_16.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEvents_4ca4536711(state, value_21, value_24)
                _roots.operands[-1].append(value_25)
                local_t2p_l4408_d220908eca_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l4407_579d757210_16.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l4408_d220908eca_25.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = _Vector([], 0)
                                local_t2p_l4409_57a0b27358_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l4409_57a0b27358_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_36)
                        value_37 = _roots.keep(Type_t2p_rt_browser_abort_ts_Signal_785____a6852ba203(value_28, value_29, False, value_30, value_34, value_35, value_36))
                        local_t2p_l4410_1923f92988_37 = _roots.bind(_Cell(value_37))
                    value_39 = _roots.keep(local_t2p_l4410_1923f92988_37)
                    value_40 = _roots.keep(value_39)
                local_t2p_l4411_2d2ba2cc9b_40 = _roots.bind(_Cell(value_40))
            with _roots.heap.statement_context:
                value_42 = local_t2p_l4407_579d757210_16.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._read_tag_37f69ecb266d05(value_42, _roots.operands[-1])
                value_44 = value_43 == 6
                if value_44:
                    try:
                        value_45 = None
                        try:
                            value_47 = local_t2p_l4407_579d757210_16.get()
                            if value_47.tag != 6:
                                raise PortableFault(1, None)
                            value_48 = value_47._read(0)
                            if value_48 is None:
                                raise PortableFault(1, None)
                            value_49 = value_48.get()
                            value_46 = value_49
                        except PortableFault as value_50:
                            value_45 = value_50
                            value_46 = None
                        if value_45 is not None:
                            raise value_45
                        value_46._cell(9).value = True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = local_t2p_l4406_26619f6434_0.get()
                _roots.operands[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _roots.operands[-1].append(value_52)
                value_53 = (value_52._fields[2].get() if value_52._addressed & (1 << 2) else value_52._fields[2])
                _roots.operands[-1].append(value_53)
                if value_53 is None:
                    raise PortableFault(1, None)
                value_54 = value_53.get()
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l4411_2d2ba2cc9b_40.get()
                _roots.operands[-1].append(value_55)
                value_56 = _roots.keep(value_54.capacity)
                try:
                    value_54.cells.append(_Cell(value_55))
                    value_57 = _roots.keep(len(value_54.cells))
                    value_54.capacity = value_56 if value_57 <= value_56 else max(value_57, max(1, value_56 * 2))
                    if value_54.capacity != value_56:
                        value_54.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_58 = local_t2p_l4411_2d2ba2cc9b_40.get()
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af = False
def fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af(state, local_t2p_l4412_7e36dbdda2_0, local_t2p_l4413_1c67031bcc_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af"
    global _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af, unit_557cc4ea44b0
    if not _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af:
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        _linked_fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af = True
    with state._heap.frame(state, (local_t2p_l4412_7e36dbdda2_0, local_t2p_l4413_1c67031bcc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4413_1c67031bcc_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                if value_5:
                    value_7 = local_t2p_l4412_7e36dbdda2_0.get()
                    _roots.operands[-1].append(value_7)
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    _roots.operands[-1].append(value_8)
                    value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                    _roots.operands[-1].append(value_11)
                    value_12 = _Cell(value_11)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell("AbortError")
                    _roots.operands[-1].append(value_13)
                    value_14 = _Cell("signal is aborted without reason")
                    _roots.operands[-1].append(value_14)
                    value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomExcept_49f04007db(state, value_12, value_13, value_14)
                    _roots.operands[-1].append(value_15)
                    value_6 = value_15
                else:
                    value_16 = local_t2p_l4413_1c67031bcc_1.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_6 = value_17
                _roots.operands[0].append(value_6)
                return value_6
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_2_f617b8fcd5 = False
def fn_t2p_rt_browser_abort_ts_jsBrowserAbort_2_f617b8fcd5(state, local_t2p_l4414_effc4e092a_0):
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbort_2_f617b8fcd5"
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_2_f617b8fcd5, unit_1b146fe98089, unit_3e8550d7330a, unit_557cc4ea44b0, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_2_f617b8fcd5:
        from pcc_web.runtime.units.runtime_source import browser_members_17f215ea43 as unit_1b146fe98089
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbort_2_f617b8fcd5 = True
    with state._heap.frame(state, (local_t2p_l4414_effc4e092a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l4414_effc4e092a_0.get()
                        _roots.operands[-1].append(value_2)
                        with _roots.heap.scope_context:
                            try:
                                value_3 = _Vector([], 0)
                                local_t2p_l4415_fe6df189ba_3 = _roots.bind(_Cell(value_3))
                            finally:
                                _roots.heap.poll()
                            value_5 = _roots.keep(local_t2p_l4415_fe6df189ba_3)
                            value_6 = _roots.keep(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l4416_4cf407ac4a_7 = _roots.bind(_Cell(value_7))
                            finally:
                                _roots.heap.poll()
                            value_9 = _roots.keep(local_t2p_l4416_4cf407ac4a_7)
                            value_10 = _roots.keep(value_9)
                        value_11 = _roots.keep(Type_t2p_rt_browser_abort_ts_JsBrowserAbort_1_d11aa36e41(value_2, value_6, value_10))
                        local_t2p_l4417_0c01ee4114_11 = _roots.bind(_Cell(value_11))
                    value_13 = _roots.keep(local_t2p_l4417_0c01ee4114_11)
                    value_14 = _roots.keep(value_13)
                local_t2p_l4418_be0c416105_14 = _roots.bind(_Cell(value_14))
            try:
                value_16 = local_t2p_l4414_effc4e092a_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[1].get() if value_17._addressed & (1 << 1) else value_17._fields[1])
                local_t2p_l4419_f3883aad9d_18 = _roots.bind(_Cell(value_18))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_20 = local_t2p_l4419_f3883aad9d_18.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("AbortController")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(False)
                _roots.operands[-1].append(value_23)
                value_24 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_21, value_22, value_23)
                _roots.operands[-1].append(value_24)
                local_t2p_l4420_22db09b107_24 = _roots.bind(_Cell(value_24))
            with _roots.heap.statement_context:
                value_26 = local_t2p_l4419_f3883aad9d_18.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("AbortController")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_27, value_28, value_29)
                _roots.operands[-1].append(value_30)
                local_t2p_l4421_3ccc38928f_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l4419_f3883aad9d_18.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("AbortSignal")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(True)
                _roots.operands[-1].append(value_35)
                value_36 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_33, value_34, value_35)
                _roots.operands[-1].append(value_36)
                local_t2p_l4422_c7c7618fe5_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                value_38 = _Cell("AbortController")
                _roots.operands[-1].append(value_38)
                value_39 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domConstr_fcdef3aaaa(state, value_38)
                _roots.operands[-1].append(value_39)
                local_t2p_l4423_2cf44da0e2_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                value_41 = local_t2p_l4420_22db09b107_24.get()
                _roots.operands[-1].append(value_41)
                value_42 = _storage._read_tag_37f69ecb266d05(value_41, _roots.operands[-1])
                value_43 = value_42 == 6
                if value_43:
                    with _roots.heap.statement_context:
                        value_44 = _roots.keep(None)
                        try:
                            value_46 = local_t2p_l4420_22db09b107_24.get()
                            _roots.operands[-1].append(value_46)
                            if value_46.tag != 6:
                                raise PortableFault(1, None)
                            value_47 = value_46._read(0)
                            _roots.operands[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _roots.operands[-1].append(value_48)
                            value_45 = value_48
                        except PortableFault as value_49:
                            value_44 = value_49
                            value_45 = None
                        value_50 = _Cell("AbortController")
                        _roots.operands[-1].append(value_50)
                        def value_51():
                            def invoke(argument0, argument1):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_51()
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c), (state, ))
                        value_52 = _roots.keep(value_51())
                        value_53 = _Cell(value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = local_t2p_l4418_be0c416105_14.get()
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        def value_56(capture0):
                            def invoke(argument1, argument2):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_29_320c274a64(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_57 = capture0.get()
                                value_58 = _Cell(value_57)
                                return value_56(value_58)
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_29_320c274a64, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_29_320c274a64), (state, capture0,))
                        value_59 = _roots.keep(value_56(value_55))
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        value_61 = local_t2p_l4423_2cf44da0e2_39.get()
                        _roots.operands[-1].append(value_61)
                        if value_61 is None:
                            raise PortableFault(1, None)
                        value_62 = value_61.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = (value_62._fields[2].get() if value_62._addressed & (1 << 2) else value_62._fields[2])
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_Internal_3357____c2c6c43fce(10, [value_50, value_53, value_60, value_64])
                        _roots.operands[-1].append(value_65)
                        if value_44 is not None:
                            raise value_44
                        value_45._cell(5).value = _storage._store_798546d244897c(value_45._cell(5).value, value_65)
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l4421_3ccc38928f_30.get()
                _roots.operands[-1].append(value_66)
                value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell("AbortController.prototype")
                _roots.operands[-1].append(value_69)
                value_70 = _Cell("signal")
                _roots.operands[-1].append(value_70)
                value_71 = _Cell("get")
                _roots.operands[-1].append(value_71)
                value_72 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_72)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                def value_74(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_31_99e8d70638(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        return value_74(value_76)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_31_99e8d70638, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_31_99e8d70638), (state, capture0,))
                value_77 = _roots.keep(value_74(value_73))
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_68, value_69, value_70, value_71, value_78)
                _roots.operands[-1].append(value_79)
            with _roots.heap.statement_context:
                value_80 = local_t2p_l4421_3ccc38928f_30.get()
                _roots.operands[-1].append(value_80)
                value_81 = _storage._copy_37f69ecb266d05(value_80, False)
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = _Cell("AbortController.prototype")
                _roots.operands[-1].append(value_83)
                value_84 = _Cell("abort")
                _roots.operands[-1].append(value_84)
                value_85 = _Cell("value")
                _roots.operands[-1].append(value_85)
                value_86 = local_t2p_l4414_effc4e092a_0.get()
                _roots.operands[-1].append(value_86)
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                def value_90(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_91 = capture0.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture1.get()
                        value_94 = _Cell(value_93)
                        return value_90(value_92, value_94)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c), (state, capture0, capture1,))
                value_95 = _roots.keep(value_90(value_87, value_89))
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_82, value_83, value_84, value_85, value_96)
                _roots.operands[-1].append(value_97)
            with _roots.heap.statement_context:
                value_98 = local_t2p_l4419_f3883aad9d_18.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = _Cell("AbortSignal")
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(False)
                _roots.operands[-1].append(value_101)
                value_102 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_jsBrowserDomClass__eae0ae7ac4(state, value_99, value_100, value_101)
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell("AbortSignal.constructor")
                _roots.operands[-1].append(value_104)
                value_105 = _Cell("abort")
                _roots.operands[-1].append(value_105)
                value_106 = _Cell("value")
                _roots.operands[-1].append(value_106)
                value_107 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_107)
                value_108 = _Cell(value_107)
                _roots.operands[-1].append(value_108)
                def value_109(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_110 = capture0.get()
                        value_111 = _Cell(value_110)
                        return value_109(value_111)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240), (state, capture0,))
                value_112 = _roots.keep(value_109(value_108))
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_103, value_104, value_105, value_106, value_113)
                _roots.operands[-1].append(value_114)
            with _roots.heap.statement_context:
                value_115 = local_t2p_l4422_c7c7618fe5_36.get()
                _roots.operands[-1].append(value_115)
                value_116 = _storage._copy_37f69ecb266d05(value_115, False)
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                value_118 = _Cell("AbortSignal.prototype")
                _roots.operands[-1].append(value_118)
                value_119 = _Cell("aborted")
                _roots.operands[-1].append(value_119)
                value_120 = _Cell("get")
                _roots.operands[-1].append(value_120)
                value_121 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                def value_123(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_124 = capture0.get()
                        value_125 = _Cell(value_124)
                        return value_123(value_125)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d), (state, capture0,))
                value_126 = _roots.keep(value_123(value_122))
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_117, value_118, value_119, value_120, value_127)
                _roots.operands[-1].append(value_128)
            with _roots.heap.statement_context:
                value_129 = local_t2p_l4422_c7c7618fe5_36.get()
                _roots.operands[-1].append(value_129)
                value_130 = _storage._copy_37f69ecb266d05(value_129, False)
                _roots.operands[-1].append(value_130)
                value_131 = _Cell(value_130)
                _roots.operands[-1].append(value_131)
                value_132 = _Cell("AbortSignal.prototype")
                _roots.operands[-1].append(value_132)
                value_133 = _Cell("reason")
                _roots.operands[-1].append(value_133)
                value_134 = _Cell("get")
                _roots.operands[-1].append(value_134)
                value_135 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_135)
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                def value_137(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_44_5e9030e9b0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_138 = capture0.get()
                        value_139 = _Cell(value_138)
                        return value_137(value_139)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_44_5e9030e9b0, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_44_5e9030e9b0), (state, capture0,))
                value_140 = _roots.keep(value_137(value_136))
                value_141 = _Cell(value_140)
                _roots.operands[-1].append(value_141)
                value_142 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_131, value_132, value_133, value_134, value_141)
                _roots.operands[-1].append(value_142)
            with _roots.heap.statement_context:
                value_143 = local_t2p_l4422_c7c7618fe5_36.get()
                _roots.operands[-1].append(value_143)
                value_144 = _storage._copy_37f69ecb266d05(value_143, False)
                _roots.operands[-1].append(value_144)
                value_145 = _Cell(value_144)
                _roots.operands[-1].append(value_145)
                value_146 = _Cell("AbortSignal.prototype")
                _roots.operands[-1].append(value_146)
                value_147 = _Cell("throwIfAborted")
                _roots.operands[-1].append(value_147)
                value_148 = _Cell("value")
                _roots.operands[-1].append(value_148)
                value_149 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                def value_151(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_152 = capture0.get()
                        value_153 = _Cell(value_152)
                        return value_151(value_153)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2), (state, capture0,))
                value_154 = _roots.keep(value_151(value_150))
                value_155 = _Cell(value_154)
                _roots.operands[-1].append(value_155)
                value_156 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_145, value_146, value_147, value_148, value_155)
                _roots.operands[-1].append(value_156)
            with _roots.heap.statement_context:
                value_157 = local_t2p_l4422_c7c7618fe5_36.get()
                _roots.operands[-1].append(value_157)
                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                _roots.operands[-1].append(value_158)
                value_159 = _Cell(value_158)
                _roots.operands[-1].append(value_159)
                value_160 = _Cell("AbortSignal.prototype")
                _roots.operands[-1].append(value_160)
                value_161 = _Cell("onabort")
                _roots.operands[-1].append(value_161)
                value_162 = _Cell("get")
                _roots.operands[-1].append(value_162)
                value_163 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(value_163)
                _roots.operands[-1].append(value_164)
                def value_165(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_48_f707e130ff(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_166 = capture0.get()
                        value_167 = _Cell(value_166)
                        return value_165(value_167)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_48_f707e130ff, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_48_f707e130ff), (state, capture0,))
                value_168 = _roots.keep(value_165(value_164))
                value_169 = _Cell(value_168)
                _roots.operands[-1].append(value_169)
                value_170 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_159, value_160, value_161, value_162, value_169)
                _roots.operands[-1].append(value_170)
            with _roots.heap.statement_context:
                value_171 = local_t2p_l4422_c7c7618fe5_36.get()
                _roots.operands[-1].append(value_171)
                value_172 = _storage._copy_37f69ecb266d05(value_171, False)
                _roots.operands[-1].append(value_172)
                value_173 = _Cell(value_172)
                _roots.operands[-1].append(value_173)
                value_174 = _Cell("AbortSignal.prototype")
                _roots.operands[-1].append(value_174)
                value_175 = _Cell("onabort")
                _roots.operands[-1].append(value_175)
                value_176 = _Cell("set")
                _roots.operands[-1].append(value_176)
                value_177 = local_t2p_l4414_effc4e092a_0.get()
                _roots.operands[-1].append(value_177)
                value_178 = _Cell(value_177)
                _roots.operands[-1].append(value_178)
                value_179 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_179)
                value_180 = _Cell(value_179)
                _roots.operands[-1].append(value_180)
                def value_181(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_182 = capture0.get()
                        value_183 = _Cell(value_182)
                        value_184 = capture1.get()
                        value_185 = _Cell(value_184)
                        return value_181(value_183, value_185)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6), (state, capture0, capture1,))
                value_186 = _roots.keep(value_181(value_178, value_180))
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = unit_1b146fe98089.fn_t2p_rt_browser_members_ts_jsBrowserMembe_df0e41c5be(state, value_173, value_174, value_175, value_176, value_187)
                _roots.operands[-1].append(value_188)
            with _roots.heap.statement_context:
                value_189 = _roots.keep(None)
                try:
                    value_191 = local_t2p_l4414_effc4e092a_0.get()
                    _roots.operands[-1].append(value_191)
                    if value_191 is None:
                        raise PortableFault(1, None)
                    value_192 = value_191.get()
                    _roots.operands[-1].append(value_192)
                    value_190 = value_192
                except PortableFault as value_193:
                    value_189 = value_193
                    value_190 = None
                value_194 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_194)
                value_195 = _Cell(value_194)
                _roots.operands[-1].append(value_195)
                def value_196(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_197 = capture0.get()
                        value_198 = _Cell(value_197)
                        return value_196(value_198)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f), (state, capture0,))
                value_199 = _roots.keep(value_196(value_195))
                if value_189 is not None:
                    raise value_189
                value_190._cell(7).value = value_199
            with _roots.heap.statement_context:
                value_200 = _roots.keep(None)
                try:
                    value_202 = local_t2p_l4414_effc4e092a_0.get()
                    _roots.operands[-1].append(value_202)
                    if value_202 is None:
                        raise PortableFault(1, None)
                    value_203 = value_202.get()
                    _roots.operands[-1].append(value_203)
                    value_201 = value_203
                except PortableFault as value_204:
                    value_200 = value_204
                    value_201 = None
                value_205 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[-1].append(value_205)
                value_206 = _Cell(value_205)
                _roots.operands[-1].append(value_206)
                def value_207(capture0):
                    def invoke(argument1, argument2, argument3, argument4, argument5, argument6, argument7):
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_208 = capture0.get()
                        value_209 = _Cell(value_208)
                        return value_207(value_209)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e), (state, capture0,))
                value_210 = _roots.keep(value_207(value_206))
                if value_200 is not None:
                    raise value_200
                value_201._cell(8).value = value_210
            try:
                value_211 = local_t2p_l4418_be0c416105_14.get()
                _roots.operands[0].append(value_211)
                return value_211
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_b986a924d0 = False
def fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_b986a924d0(state, local_t2p_l4424_2fdbad544e_0) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_b986a924d0"
    global _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_b986a924d0, unit_51fda80c043a, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_b986a924d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_abort_ts_jsBrowserAbortRe_b986a924d0 = True
    with state._heap.frame(state, (local_t2p_l4424_2fdbad544e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4425_a3386ca1ce_1 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l4425_a3386ca1ce_1
                            value_4 = local_t2p_l4424_2fdbad544e_0.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = (value_5._fields[2].get() if value_5._addressed & (1 << 2) else value_5._fields[2])
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_3 < value_10
                            value_12 = value_11
                        finally:
                            _roots.heap.poll()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_13 = _roots.keep(None)
                                try:
                                    value_15 = local_t2p_l4424_2fdbad544e_0.get()
                                    _roots.operands[-1].append(value_15)
                                    if value_15 is None:
                                        raise PortableFault(1, None)
                                    value_16 = value_15.get()
                                    _roots.operands[-1].append(value_16)
                                    value_17 = (value_16._fields[2].get() if value_16._addressed & (1 << 2) else value_16._fields[2])
                                    _roots.operands[-1].append(value_17)
                                    if value_17 is None:
                                        raise PortableFault(1, None)
                                    value_18 = value_17.get()
                                    _roots.operands[-1].append(value_18)
                                    value_19 = local_t2p_l4425_a3386ca1ce_1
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
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    _roots.operands[-1].append(value_23)
                                    value_14 = value_23
                                except PortableFault as value_24:
                                    value_13 = value_24
                                    value_14 = None
                                with _roots.heap.scope_context:
                                    try:
                                        value_25 = _Vector([], 0)
                                        local_t2p_l4426_1bf0a68516_25 = _roots.bind(_Cell(value_25))
                                    finally:
                                        _roots.heap.poll()
                                    value_27 = _roots.keep(local_t2p_l4426_1bf0a68516_25)
                                    value_28 = _roots.keep(value_27)
                                if value_13 is not None:
                                    raise value_13
                                value_14._cell(4).value = value_28
                            with _roots.heap.statement_context:
                                value_29 = _roots.keep(None)
                                try:
                                    value_31 = local_t2p_l4424_2fdbad544e_0.get()
                                    _roots.operands[-1].append(value_31)
                                    if value_31 is None:
                                        raise PortableFault(1, None)
                                    value_32 = value_31.get()
                                    _roots.operands[-1].append(value_32)
                                    value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                    _roots.operands[-1].append(value_33)
                                    if value_33 is None:
                                        raise PortableFault(1, None)
                                    value_34 = value_33.get()
                                    _roots.operands[-1].append(value_34)
                                    value_35 = local_t2p_l4425_a3386ca1ce_1
                                    value_36 = _roots.keep(value_35)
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
                                    _roots.operands[-1].append(value_38)
                                    if value_38 is None:
                                        raise PortableFault(1, None)
                                    value_39 = value_38.get()
                                    _roots.operands[-1].append(value_39)
                                    value_30 = value_39
                                except PortableFault as value_40:
                                    value_29 = value_40
                                    value_30 = None
                                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                                _roots.operands[-1].append(value_41)
                                if value_29 is not None:
                                    raise value_29
                                value_30._cell(5).value = _storage._store_37f69ecb266d05(value_30._cell(5).value, value_41)
                            with _roots.heap.statement_context:
                                value_42 = _roots.keep(None)
                                try:
                                    value_44 = local_t2p_l4424_2fdbad544e_0.get()
                                    _roots.operands[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _roots.operands[-1].append(value_45)
                                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                                    _roots.operands[-1].append(value_46)
                                    if value_46 is None:
                                        raise PortableFault(1, None)
                                    value_47 = value_46.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = local_t2p_l4425_a3386ca1ce_1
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
                                    _roots.operands[-1].append(value_51)
                                    if value_51 is None:
                                        raise PortableFault(1, None)
                                    value_52 = value_51.get()
                                    _roots.operands[-1].append(value_52)
                                    value_43 = value_52
                                except PortableFault as value_53:
                                    value_42 = value_53
                                    value_43 = None
                                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_54)
                                if value_42 is not None:
                                    raise value_42
                                value_43._cell(6).value = _storage._store_37f69ecb266d05(value_43._cell(6).value, value_54)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_55 = local_t2p_l4425_a3386ca1ce_1
                                value_56 = value_55 + 1.0
                                local_t2p_l4425_a3386ca1ce_1 = value_56
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_57 = _roots.keep(None)
                try:
                    value_59 = local_t2p_l4424_2fdbad544e_0.get()
                    _roots.operands[-1].append(value_59)
                    if value_59 is None:
                        raise PortableFault(1, None)
                    value_60 = value_59.get()
                    _roots.operands[-1].append(value_60)
                    value_58 = value_60
                except PortableFault as value_61:
                    value_57 = value_61
                    value_58 = None
                with _roots.heap.scope_context:
                    try:
                        value_62 = _Vector([], 0)
                        local_t2p_l4427_ce68c5d3fd_62 = _roots.bind(_Cell(value_62))
                    finally:
                        _roots.heap.poll()
                    value_64 = _roots.keep(local_t2p_l4427_ce68c5d3fd_62)
                    value_65 = _roots.keep(value_64)
                if value_57 is not None:
                    raise value_57
                value_58._cell(1).value = value_65
            with _roots.heap.statement_context:
                value_66 = _roots.keep(None)
                try:
                    value_68 = local_t2p_l4424_2fdbad544e_0.get()
                    _roots.operands[-1].append(value_68)
                    if value_68 is None:
                        raise PortableFault(1, None)
                    value_69 = value_68.get()
                    _roots.operands[-1].append(value_69)
                    value_67 = value_69
                except PortableFault as value_70:
                    value_66 = value_70
                    value_67 = None
                with _roots.heap.scope_context:
                    try:
                        value_71 = _Vector([], 0)
                        local_t2p_l4428_5307388fe3_71 = _roots.bind(_Cell(value_71))
                    finally:
                        _roots.heap.poll()
                    value_73 = _roots.keep(local_t2p_l4428_5307388fe3_71)
                    value_74 = _roots.keep(value_73)
                if value_66 is not None:
                    raise value_66
                value_67._cell(2).value = value_74
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c(state, local_t2p_l4429_765d04e3d5_0, local_t2p_l4430_05f5f9e154_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_27_d6cbb67f9c = True
    with state._heap.frame(state, (local_t2p_l4429_765d04e3d5_0, local_t2p_l4430_05f5f9e154_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("Failed to construct 'AbortController': Please use the 'new' operator, this DOM object constructor cannot be called as a function.")
                _roots.operands[-1].append(value_3)
                value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_3)
                _roots.operands[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_29_320c274a64(state, local_t2p_l4431_4cf2255007_0, local_t2p_l4432_10368c9de9_1, local_t2p_l4433_ab836dc5f3_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_29_320c274a64"
    with state._heap.frame(state, (local_t2p_l4431_4cf2255007_0, local_t2p_l4432_10368c9de9_1, local_t2p_l4433_ab836dc5f3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4431_4cf2255007_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l4434_e45882e09f_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l4431_4cf2255007_0.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[1].get() if value_9._addressed & (1 << 1) else value_9._fields[1])
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l4432_10368c9de9_1.get()
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        value_14 = local_t2p_l4434_e45882e09f_6.get()
                        value_15 = Type_t2p_rt_browser_abort_ts_Controller_946___3c2fd40034(value_13, value_14)
                        local_t2p_l4435_23616e3d0c_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l4435_23616e3d0c_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _roots.keep(value_11.capacity)
                try:
                    value_11.cells.append(_Cell(value_18))
                    value_20 = _roots.keep(len(value_11.cells))
                    value_11.capacity = value_19 if value_20 <= value_19 else max(value_20, max(1, value_19 * 2))
                    if value_11.capacity != value_19:
                        value_11.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_21 = local_t2p_l4432_10368c9de9_1.get()
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_31_99e8d70638(state, local_t2p_l4436_45edef5c5b_0, local_t2p_l4437_65bde3bdfe_1, local_t2p_l4438_338a094948_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_31_99e8d70638"
    with state._heap.frame(state, (local_t2p_l4436_45edef5c5b_0, local_t2p_l4437_65bde3bdfe_1, local_t2p_l4438_338a094948_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4436_45edef5c5b_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4437_65bde3bdfe_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[1].get() if value_10._addressed & (1 << 1) else value_10._fields[1])
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[0].get() if value_12._addressed & (1 << 0) else value_12._fields[0])
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6(state, local_t2p_l4439_185b0a5e71_0, local_t2p_l4440_a7a454cab8_1):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6, unit_8bbb157562b1, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6 = True
    with state._heap.frame(state, (local_t2p_l4439_185b0a5e71_0, local_t2p_l4440_a7a454cab8_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l4439_185b0a5e71_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4440_a7a454cab8_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_c1e85a5821(state, value_6, value_8)
            with _roots.heap.statement_context:
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c(state, local_t2p_l4441_5b963ab194_0, local_t2p_l4442_47b25af060_1, local_t2p_l4443_34c0fa8164_2, local_t2p_l4444_06de83821a_3):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_33_700cf4d34c = True
    with state._heap.frame(state, (local_t2p_l4441_5b963ab194_0, local_t2p_l4442_47b25af060_1, local_t2p_l4443_34c0fa8164_2, local_t2p_l4444_06de83821a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4442_47b25af060_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4443_34c0fa8164_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_abort_ts_controller_1358__4f7c2304ee(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _roots.operands[-1].append(value_11)
                value_12 = (value_11._fields[1].get() if value_11._addressed & (1 << 1) else value_11._fields[1])
                _roots.operands[-1].append(value_12)
                local_t2p_l4445_7c1a290d47_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l4445_7c1a290d47_12.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_17)
                        _roots.operands[0].append(value_17)
                        return value_17
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = _roots.keep(None)
                try:
                    value_20 = local_t2p_l4445_7c1a290d47_12.get()
                    _roots.operands[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    _roots.operands[-1].append(value_21)
                    value_19 = value_21
                except PortableFault as value_22:
                    value_18 = value_22
                    value_19 = None
                value_23 = local_t2p_l4442_47b25af060_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l4444_06de83821a_3.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(0.0)
                _roots.operands[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_26, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af(state, value_24, value_29)
                _roots.operands[-1].append(value_30)
                if value_18 is not None:
                    raise value_18
                value_19._cell(3).value = _storage._store_37f69ecb266d05(value_19._cell(3).value, value_30)
            try:
                value_31 = None
                try:
                    value_33 = local_t2p_l4445_7c1a290d47_12.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_32 = value_34
                except PortableFault as value_35:
                    value_31 = value_35
                    value_32 = None
                if value_31 is not None:
                    raise value_31
                value_32._cell(2).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4446_81ce12e2c7_35 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_37 = local_t2p_l4446_81ce12e2c7_35
                            value_38 = local_t2p_l4445_7c1a290d47_12.get()
                            if value_38 is None:
                                raise PortableFault(1, None)
                            value_39 = value_38.get()
                            value_40 = (value_39._fields[4].get() if value_39._addressed & (1 << 4) else value_39._fields[4])
                            if value_40 is None:
                                raise PortableFault(1, None)
                            value_41 = value_40.get()
                            value_42 = len(value_41.cells)
                            value_43 = int(value_42) & ((1 << 64) - 1)
                            value_44 = float(value_43)
                            value_45 = value_37 < value_44
                            value_46 = value_45
                        finally:
                            _roots.heap.poll()
                        if not value_46:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_47 = local_t2p_l4445_7c1a290d47_12.get()
                                    if value_47 is None:
                                        raise PortableFault(1, None)
                                    value_48 = value_47.get()
                                    value_49 = (value_48._fields[4].get() if value_48._addressed & (1 << 4) else value_48._fields[4])
                                    if value_49 is None:
                                        raise PortableFault(1, None)
                                    value_50 = value_49.get()
                                    value_51 = local_t2p_l4446_81ce12e2c7_35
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
                                    local_t2p_l4447_a09d090b09_54 = _roots.bind(_Cell(value_54))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_56 = local_t2p_l4447_a09d090b09_54.get()
                                    _roots.operands[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = (value_57._fields[0].get() if value_57._addressed & (1 << 0) else value_57._fields[0])
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = local_t2p_l4447_a09d090b09_54.get()
                                    _roots.operands[-1].append(value_60)
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = local_t2p_l4447_a09d090b09_54.get()
                                    _roots.operands[-1].append(value_64)
                                    if value_64 is None:
                                        raise PortableFault(1, None)
                                    value_65 = value_64.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = (value_65._fields[2].get() if value_65._addressed & (1 << 2) else value_65._fields[2])
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = local_t2p_l4447_a09d090b09_54.get()
                                    _roots.operands[-1].append(value_69)
                                    if value_69 is None:
                                        raise PortableFault(1, None)
                                    value_70 = value_69.get()
                                    _roots.operands[-1].append(value_70)
                                    value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_59, value_63, value_68, value_72)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_74 = local_t2p_l4446_81ce12e2c7_35
                                value_75 = value_74 + 1.0
                                local_t2p_l4446_81ce12e2c7_35 = value_75
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_76 = _roots.keep(None)
                try:
                    value_78 = local_t2p_l4445_7c1a290d47_12.get()
                    _roots.operands[-1].append(value_78)
                    if value_78 is None:
                        raise PortableFault(1, None)
                    value_79 = value_78.get()
                    _roots.operands[-1].append(value_79)
                    value_77 = value_79
                except PortableFault as value_80:
                    value_76 = value_80
                    value_77 = None
                with _roots.heap.scope_context:
                    try:
                        value_81 = _Vector([], 0)
                        local_t2p_l4448_d10b84f774_81 = _roots.bind(_Cell(value_81))
                    finally:
                        _roots.heap.poll()
                    value_83 = _roots.keep(local_t2p_l4448_d10b84f774_81)
                    value_84 = _roots.keep(value_83)
                if value_76 is not None:
                    raise value_76
                value_77._cell(4).value = value_84
            with _roots.heap.statement_context:
                value_85 = local_t2p_l4441_5b963ab194_0.get()
                _roots.operands[-1].append(value_85)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = _Cell("Event")
                _roots.operands[-1].append(value_87)
                value_88 = _Cell("abort")
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(False)
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(False)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(False)
                _roots.operands[-1].append(value_91)
                value_92 = _Cell(True)
                _roots.operands[-1].append(value_92)
                value_93 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventV_08af23bcc2(state, value_86, value_87, value_88, value_89, value_90, value_91, value_92)
                _roots.operands[-1].append(value_93)
                local_t2p_l4449_4669a2e9bc_93 = _roots.bind(_Cell(value_93))
            with _roots.heap.statement_context:
                value_95 = local_t2p_l4441_5b963ab194_0.get()
                _roots.operands[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _roots.operands[-1].append(value_96)
                value_97 = (value_96._fields[6].get() if value_96._addressed & (1 << 6) else value_96._fields[6])
                _roots.operands[-1].append(value_97)
                value_98 = local_t2p_l4445_7c1a290d47_12.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                value_100 = local_t2p_l4449_4669a2e9bc_93.get()
                _roots.operands[-1].append(value_100)
                value_101 = _Cell(value_100)
                _roots.operands[-1].append(value_101)
                def value_102(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6(state, capture0, capture1)
                    def clone():
                        value_103 = capture0.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture1.get()
                        value_106 = _Cell(value_105)
                        return value_102(value_104, value_106)
                    return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_39_c8800f9cc6), (state, capture0, capture1,))
                value_107 = _roots.keep(value_102(value_99, value_101))
                if value_97 is None:
                    raise PortableFault(1, None)
                value_108 = value_97.invoke(value_107)
                _roots.operands[-1].append(value_108)
                _roots.operands[0].append(value_108)
                return value_108
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240(state, local_t2p_l4450_900257ba4f_0, local_t2p_l4451_6b7ecae175_1, local_t2p_l4452_36d5d62f39_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_41_31080fe240 = True
    with state._heap.frame(state, (local_t2p_l4450_900257ba4f_0, local_t2p_l4451_6b7ecae175_1, local_t2p_l4452_36d5d62f39_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4450_900257ba4f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_browser_abort_ts_freshSignal_1618_d801255b37(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l4453_832a8dbaf8_6 = _roots.bind(_Cell(value_6))
            try:
                value_8 = None
                try:
                    value_10 = local_t2p_l4453_832a8dbaf8_6.get()
                    if value_10 is None:
                        raise PortableFault(1, None)
                    value_11 = value_10.get()
                    value_9 = value_11
                except PortableFault as value_12:
                    value_8 = value_12
                    value_9 = None
                if value_8 is not None:
                    raise value_8
                value_9._cell(2).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    value_15 = local_t2p_l4453_832a8dbaf8_6.get()
                    _roots.operands[-1].append(value_15)
                    if value_15 is None:
                        raise PortableFault(1, None)
                    value_16 = value_15.get()
                    _roots.operands[-1].append(value_16)
                    value_14 = value_16
                except PortableFault as value_17:
                    value_13 = value_17
                    value_14 = None
                value_18 = local_t2p_l4450_900257ba4f_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l4452_36d5d62f39_2.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(0.0)
                _roots.operands[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_21, value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = fn_t2p_rt_browser_abort_ts_reasonValue_2051_95caca62af(state, value_19, value_24)
                _roots.operands[-1].append(value_25)
                if value_13 is not None:
                    raise value_13
                value_14._cell(3).value = _storage._store_37f69ecb266d05(value_14._cell(3).value, value_25)
            try:
                value_26 = local_t2p_l4453_832a8dbaf8_6.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d(state, local_t2p_l4454_4163a18d83_0, local_t2p_l4455_11d2897e89_1, local_t2p_l4456_1e16f34301_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d, unit_c5fed1039dd5
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_43_84523b2c0d = True
    with state._heap.frame(state, (local_t2p_l4454_4163a18d83_0, local_t2p_l4455_11d2897e89_1, local_t2p_l4456_1e16f34301_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4454_4163a18d83_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4455_11d2897e89_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[2].get() if value_10._addressed & (1 << 2) else value_10._fields[2])
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsBoolean_13412____19cc105b7b(state, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_44_5e9030e9b0(state, local_t2p_l4457_bb8e6c8624_0, local_t2p_l4458_43e0632b4b_1, local_t2p_l4459_8ac8729edc_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_44_5e9030e9b0"
    with state._heap.frame(state, (local_t2p_l4457_bb8e6c8624_0, local_t2p_l4458_43e0632b4b_1, local_t2p_l4459_8ac8729edc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4457_bb8e6c8624_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4458_43e0632b4b_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[3].get() if value_10._addressed & (1 << 3) else value_10._fields[3])
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2(state, local_t2p_l4460_da3259dc5f_0, local_t2p_l4461_3a8ba8cc10_1, local_t2p_l4462_8e720061ae_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_46_d464b9ede2 = True
    with state._heap.frame(state, (local_t2p_l4460_da3259dc5f_0, local_t2p_l4461_3a8ba8cc10_1, local_t2p_l4462_8e720061ae_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4460_da3259dc5f_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4461_3a8ba8cc10_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l4463_fc67a7ff88_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l4463_fc67a7ff88_9.get()
                _roots.operands[-1].append(value_11)
                if value_11 is None:
                    raise PortableFault(1, None)
                value_12 = value_11.get()
                _roots.operands[-1].append(value_12)
                value_13 = (value_12._fields[2].get() if value_12._addressed & (1 << 2) else value_12._fields[2])
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l4463_fc67a7ff88_9.get()
                        _roots.operands[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = (value_15._fields[3].get() if value_15._addressed & (1 << 3) else value_15._fields[3])
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        raise _Thrown("_exception_37f69ecb266d05", value_17, True)
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_18)
                raise _Return(value_18)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_browser_abort_ts_t2p_static_fn_48_f707e130ff(state, local_t2p_l4464_9b54628ee5_0, local_t2p_l4465_5d3b453648_1, local_t2p_l4466_2e44ab744c_2):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_48_f707e130ff"
    with state._heap.frame(state, (local_t2p_l4464_9b54628ee5_0, local_t2p_l4465_5d3b453648_1, local_t2p_l4466_2e44ab744c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l4464_9b54628ee5_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l4465_5d3b453648_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[5].get() if value_10._addressed & (1 << 5) else value_10._fields[5])
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105(state, local_t2p_l4467_73f9804322_0, local_t2p_l4468_aaf851e922_1, local_t2p_l4469_80a5a94dfb_2, local_t2p_l4470_be73c52847_3, local_t2p_l4471_e3ad1b7957_4, local_t2p_l4472_1b6775ed9d_5):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105, unit_6ae9d39a37b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105:
        from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105 = True
    with state._heap.frame(state, (local_t2p_l4467_73f9804322_0, local_t2p_l4468_aaf851e922_1, local_t2p_l4469_80a5a94dfb_2, local_t2p_l4470_be73c52847_3, local_t2p_l4471_e3ad1b7957_4, local_t2p_l4472_1b6775ed9d_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l4468_aaf851e922_1.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[5].get() if value_8._addressed & (1 << 5) else value_8._fields[5])
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l4468_aaf851e922_1.get()
                _roots.operands[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _roots.operands[-1].append(value_13)
                value_14 = (value_13._fields[0].get() if value_13._addressed & (1 << 0) else value_13._fields[0])
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l4472_1b6775ed9d_5.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_11, value_16, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l4473_bbf932f9e6_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l4473_bbf932f9e6_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._read_tag_37f69ecb266d05(value_21, _roots.operands[-1])
                value_23 = value_22 == 2
                value_24 = value_23
                if value_23:
                    value_25 = local_t2p_l4473_bbf932f9e6_19.get()
                    _roots.operands[-1].append(value_25)
                    if value_25.tag != 2:
                        raise PortableFault(1, None)
                    value_26 = value_25._read(0)
                    value_27 = _roots.keep(not (value_26))
                    value_24 = value_27
                if value_24:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l4467_73f9804322_0.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l4472_1b6775ed9d_5.get()
                        _roots.operands[-1].append(value_30)
                        if value_30 is None:
                            raise PortableFault(1, None)
                        value_31 = value_30.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _roots.keep(0.0)
                        if math.isnan(value_32):
                            value_32 = 0
                        elif math.isinf(value_32):
                            value_32 = ((1 << 64) - 1) if value_32 > 0 else 0
                        else:
                            value_32 = int(value_32)
                        value_33 = int(value_32) & ((1 << 64) - 1)
                        if value_33 < 0 or value_33 >= len(value_31.cells):
                            raise PortableFault(1, None)
                        value_34 = value_31.cells[value_33].get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_jsBrowserEventL_a6a96918bd(state, value_29, value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_02f6b97762(state, value_38)
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6 = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6(state, local_t2p_l4474_96c537cd61_0, local_t2p_l4475_ef4c91f145_1, local_t2p_l4476_23648194d7_2, local_t2p_l4477_1aa4640785_3):
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_b33da46ed721, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_49_c62e061de6 = True
    with state._heap.frame(state, (local_t2p_l4474_96c537cd61_0, local_t2p_l4475_ef4c91f145_1, local_t2p_l4476_23648194d7_2, local_t2p_l4477_1aa4640785_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l4475_ef4c91f145_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l4476_23648194d7_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733(state, value_6, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l4478_01224fc9c7_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l4477_1aa4640785_3.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(0.0)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_13, value_14)
                _roots.operands[-1].append(value_15)
                local_t2p_l4479_edc4c70850_15 = _roots.bind(_Cell(value_15))
            with _roots.heap.statement_context:
                value_17 = local_t2p_l4479_edc4c70850_15.get()
                _roots.operands[-1].append(value_17)
                value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_19)
                value_21 = _roots.keep(not (value_20))
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = _roots.keep(None)
                        try:
                            value_24 = local_t2p_l4478_01224fc9c7_10.get()
                            _roots.operands[-1].append(value_24)
                            if value_24 is None:
                                raise PortableFault(1, None)
                            value_25 = value_24.get()
                            _roots.operands[-1].append(value_25)
                            value_23 = value_25
                        except PortableFault as value_26:
                            value_22 = value_26
                            value_23 = None
                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsNull_13171____5fba21fc68(state)
                        _roots.operands[-1].append(value_27)
                        if value_22 is not None:
                            raise value_22
                        value_23._cell(5).value = _storage._store_37f69ecb266d05(value_23._cell(5).value, value_27)
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l4478_01224fc9c7_10.get()
                        _roots.operands[-1].append(value_28)
                        if value_28 is None:
                            raise PortableFault(1, None)
                        value_29 = value_28.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = (value_29._fields[6].get() if value_29._addressed & (1 << 6) else value_29._fields[6])
                        _roots.operands[-1].append(value_30)
                        value_31 = _storage._read_tag_37f69ecb266d05(value_30, _roots.operands[-1])
                        value_32 = value_31 != 0
                        if value_32:
                            with _roots.heap.statement_context:
                                value_33 = local_t2p_l4478_01224fc9c7_10.get()
                                _roots.operands[-1].append(value_33)
                                if value_33 is None:
                                    raise PortableFault(1, None)
                                value_34 = value_33.get()
                                _roots.operands[-1].append(value_34)
                                value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                                _roots.operands[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell("abort")
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l4478_01224fc9c7_10.get()
                                _roots.operands[-1].append(value_38)
                                if value_38 is None:
                                    raise PortableFault(1, None)
                                value_39 = value_38.get()
                                _roots.operands[-1].append(value_39)
                                value_40 = (value_39._fields[6].get() if value_39._addressed & (1 << 6) else value_39._fields[6])
                                _roots.operands[-1].append(value_40)
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                _roots.operands[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(False)
                                _roots.operands[-1].append(value_43)
                                value_44 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_424fc053e3(state, value_36, value_37, value_42, value_43)
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_45 = _roots.keep(None)
                        try:
                            value_47 = local_t2p_l4478_01224fc9c7_10.get()
                            _roots.operands[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _roots.operands[-1].append(value_48)
                            value_46 = value_48
                        except PortableFault as value_49:
                            value_45 = value_49
                            value_46 = None
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_50)
                        if value_45 is not None:
                            raise value_45
                        value_46._cell(6).value = _storage._store_37f69ecb266d05(value_46._cell(6).value, value_50)
                    with _roots.heap.statement_context:
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_51)
                        _roots.operands[0].append(value_51)
                        return value_51
                else:
                    pass
            try:
                value_52 = None
                try:
                    value_54 = local_t2p_l4478_01224fc9c7_10.get()
                    if value_54 is None:
                        raise PortableFault(1, None)
                    value_55 = value_54.get()
                    value_53 = value_55
                except PortableFault as value_56:
                    value_52 = value_56
                    value_53 = None
                value_57 = local_t2p_l4479_edc4c70850_15.get()
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                if value_52 is not None:
                    raise value_52
                value_53._cell(5).value = _storage._store_37f69ecb266d05(value_53._cell(5).value, value_58)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_59 = local_t2p_l4478_01224fc9c7_10.get()
                _roots.operands[-1].append(value_59)
                if value_59 is None:
                    raise PortableFault(1, None)
                value_60 = value_59.get()
                _roots.operands[-1].append(value_60)
                value_61 = (value_60._fields[6].get() if value_60._addressed & (1 << 6) else value_60._fields[6])
                _roots.operands[-1].append(value_61)
                value_62 = _storage._read_tag_37f69ecb266d05(value_61, _roots.operands[-1])
                value_63 = value_62 == 0
                if value_63:
                    with _roots.heap.statement_context:
                        value_64 = _roots.keep(None)
                        try:
                            value_66 = local_t2p_l4478_01224fc9c7_10.get()
                            _roots.operands[-1].append(value_66)
                            if value_66 is None:
                                raise PortableFault(1, None)
                            value_67 = value_66.get()
                            _roots.operands[-1].append(value_67)
                            value_65 = value_67
                        except PortableFault as value_68:
                            value_64 = value_68
                            value_65 = None
                        value_69 = _Cell("")
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell(1.0)
                        _roots.operands[-1].append(value_70)
                        value_71 = _Cell("function () { [native code] }")
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(False)
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(True)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l4474_96c537cd61_0.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = local_t2p_l4478_01224fc9c7_10.get()
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _roots.operands[-1].append(value_77)
                        def value_78(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_79 = capture0.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture1.get()
                                value_82 = _Cell(value_81)
                                return value_78(value_80, value_82)
                            return _Function(fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105, invoke, clone, state._function_code(fn_t2p_rt_browser_abort_ts_t2p_static_fn_54_910dcdd105), (state, capture0, capture1,))
                        value_83 = _roots.keep(value_78(value_75, value_77))
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_69, value_70, value_71, value_72, value_73, value_84)
                        _roots.operands[-1].append(value_85)
                        if value_64 is not None:
                            raise value_64
                        value_65._cell(6).value = _storage._store_37f69ecb266d05(value_65._cell(6).value, value_85)
                    with _roots.heap.statement_context:
                        value_86 = local_t2p_l4478_01224fc9c7_10.get()
                        _roots.operands[-1].append(value_86)
                        if value_86 is None:
                            raise PortableFault(1, None)
                        value_87 = value_86.get()
                        _roots.operands[-1].append(value_87)
                        value_88 = (value_87._fields[1].get() if value_87._addressed & (1 << 1) else value_87._fields[1])
                        _roots.operands[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell("abort")
                        _roots.operands[-1].append(value_90)
                        value_91 = local_t2p_l4478_01224fc9c7_10.get()
                        _roots.operands[-1].append(value_91)
                        if value_91 is None:
                            raise PortableFault(1, None)
                        value_92 = value_91.get()
                        _roots.operands[-1].append(value_92)
                        value_93 = (value_92._fields[6].get() if value_92._addressed & (1 << 6) else value_92._fields[6])
                        _roots.operands[-1].append(value_93)
                        value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(False)
                        _roots.operands[-1].append(value_96)
                        value_97 = _Cell(False)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(False)
                        _roots.operands[-1].append(value_98)
                        value_99 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_e56fe6d834(state, value_89, value_90, value_95, value_96, value_97, value_98)
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_100)
                _roots.operands[0].append(value_100)
                return value_100
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f(state, local_t2p_l4480_a0a6c8dd83_0, local_t2p_l4481_b2022ef107_1, local_t2p_l4482_a2d4d9a5e4_2) -> bool:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f, unit_232313f05355, unit_ac2a4879f67a
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_58_8ca551228f = True
    with state._heap.frame(state, (local_t2p_l4480_a0a6c8dd83_0, local_t2p_l4481_b2022ef107_1, local_t2p_l4482_a2d4d9a5e4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l4483_97db60f39c_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l4483_97db60f39c_3
                            value_6 = local_t2p_l4480_a0a6c8dd83_0.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = (value_7._fields[2].get() if value_7._addressed & (1 << 2) else value_7._fields[2])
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
                                value_15 = local_t2p_l4481_b2022ef107_1.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                _roots.operands[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _roots.operands[-1].append(value_17)
                                value_18 = local_t2p_l4480_a0a6c8dd83_0.get()
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = (value_19._fields[2].get() if value_19._addressed & (1 << 2) else value_19._fields[2])
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l4483_97db60f39c_3
                                value_23 = _roots.keep(value_22)
                                if math.isnan(value_23):
                                    value_23 = 0
                                elif math.isinf(value_23):
                                    value_23 = ((1 << 64) - 1) if value_23 > 0 else 0
                                else:
                                    value_23 = int(value_23)
                                value_24 = int(value_23) & ((1 << 64) - 1)
                                if value_24 < 0 or value_24 >= len(value_21.cells):
                                    raise PortableFault(1, None)
                                value_25 = value_21.cells[value_24].get()
                                _roots.operands[-1].append(value_25)
                                if value_25 is None:
                                    raise PortableFault(1, None)
                                value_26 = value_25.get()
                                _roots.operands[-1].append(value_26)
                                value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                                _roots.operands[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsSameValue_108105____31819264ec(state, value_17, value_29)
                                if value_30:
                                    try:
                                        value_31 = local_t2p_l4480_a0a6c8dd83_0.get()
                                        if value_31 is None:
                                            raise PortableFault(1, None)
                                        value_32 = value_31.get()
                                        value_33 = (value_32._fields[2].get() if value_32._addressed & (1 << 2) else value_32._fields[2])
                                        if value_33 is None:
                                            raise PortableFault(1, None)
                                        value_34 = value_33.get()
                                        value_35 = local_t2p_l4483_97db60f39c_3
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
                                        if value_38 is None:
                                            raise PortableFault(1, None)
                                        value_39 = value_38.get()
                                        value_40 = (value_39._fields[2].get() if value_39._addressed & (1 << 2) else value_39._fields[2])
                                        return value_40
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
                                value_41 = local_t2p_l4483_97db60f39c_3
                                value_42 = value_41 + 1.0
                                local_t2p_l4483_97db60f39c_3 = value_42
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_43 = local_t2p_l4482_a2d4d9a5e4_2.get()
                value_44 = value_43 + "Failed to read the 'signal' property from 'AddEventListenerOptions': Failed to convert value to 'AbortSignal'."
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsThrowTypeError_87744____b6722fff13(state, value_45)
                _roots.operands[-1].append(value_46)
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e = False
def fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e(state, local_t2p_l4484_89303c79b1_0, local_t2p_l4485_e420d978ed_1, local_t2p_l4486_f42f974e33_2, local_t2p_l4487_d5d5704fa8_3, local_t2p_l4488_b8c2178a11_4, local_t2p_l4489_2b48f818cb_5, local_t2p_l4490_1fa1a0cd3b_6, local_t2p_l4491_ef1fe0243a_7) -> None:
    "Generated function: fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e"
    global _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e, unit_b33da46ed721
    if not _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e:
        from pcc_web.runtime.units.runtime_source import browser_event_dispatch_886602b56f as unit_b33da46ed721
        _linked_fn_t2p_rt_browser_abort_ts_t2p_static_fn_61_678b359c5e = True
    with state._heap.frame(state, (local_t2p_l4484_89303c79b1_0, local_t2p_l4485_e420d978ed_1, local_t2p_l4486_f42f974e33_2, local_t2p_l4487_d5d5704fa8_3, local_t2p_l4488_b8c2178a11_4, local_t2p_l4489_2b48f818cb_5, local_t2p_l4490_1fa1a0cd3b_6, local_t2p_l4491_ef1fe0243a_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l4484_89303c79b1_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l4485_e420d978ed_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = fn_t2p_rt_browser_abort_ts_signal_1122____abe6146733(state, value_10, value_13)
                _roots.operands[-1].append(value_14)
                local_t2p_l4492_53f1baf2f9_14 = _roots.bind(_Cell(value_14))
            with _roots.heap.statement_context:
                value_16 = local_t2p_l4492_53f1baf2f9_14.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                _roots.operands[-1].append(value_17)
                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                value_19 = _roots.keep(not (value_18))
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l4486_f42f974e33_2.get()
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = local_t2p_l4487_d5d5704fa8_3.get()
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = local_t2p_l4488_b8c2178a11_4.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l4489_2b48f818cb_5.get()
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l4490_1fa1a0cd3b_6.get()
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    value_32 = local_t2p_l4491_ef1fe0243a_7.get()
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = unit_b33da46ed721.fn_t2p_rt_browser_event_dispatch_ts_jsBrows_b5ce1533a2(state, value_22, value_24, value_27, value_29, value_31, value_33)
                    value_20 = value_34
                if value_20:
                    with _roots.heap.statement_context:
                        value_35 = local_t2p_l4492_53f1baf2f9_14.get()
                        _roots.operands[-1].append(value_35)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = (value_36._fields[4].get() if value_36._addressed & (1 << 4) else value_36._fields[4])
                        _roots.operands[-1].append(value_37)
                        if value_37 is None:
                            raise PortableFault(1, None)
                        value_38 = value_37.get()
                        _roots.operands[-1].append(value_38)
                        with _roots.heap.scope_context:
                            try:
                                value_39 = local_t2p_l4486_f42f974e33_2.get()
                                value_40 = local_t2p_l4487_d5d5704fa8_3.get()
                                value_41 = local_t2p_l4488_b8c2178a11_4.get()
                                value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                value_43 = local_t2p_l4489_2b48f818cb_5.get()
                                value_44 = Type_t2p_rt_browser_abort_ts_AbortBinding_656_acec24833f(value_39, value_40, value_42, value_43)
                                local_t2p_l4493_0cc4c2dea8_44 = _roots.bind(_Cell(value_44))
                            finally:
                                _roots.heap.poll()
                            value_46 = _roots.keep(local_t2p_l4493_0cc4c2dea8_44)
                            value_47 = _roots.keep(value_46)
                        value_48 = _roots.keep(value_38.capacity)
                        try:
                            value_38.cells.append(_Cell(value_47))
                            value_49 = _roots.keep(len(value_38.cells))
                            value_38.capacity = value_48 if value_49 <= value_48 else max(value_49, max(1, value_48 * 2))
                            if value_38.capacity != value_48:
                                value_38.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value
