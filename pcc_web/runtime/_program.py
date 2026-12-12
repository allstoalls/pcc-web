# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_web.runtime.units.runtime_source import browser_animation_state_da980145a4 as unit_1724ceb56ad6
from pcc_web.runtime.units.runtime_source import browser_presentation_7603052a9c as unit_1fd1babd2492
from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
from pcc_web.runtime.units.runtime_source import browser_focus_8399f17698 as unit_5194114b9483
from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
from pcc_web.runtime.units.public_source import browser_ascii_636d690bc1 as unit_f99d6a04db0c
from pcc_js.runtime._program import _initialize as initialize_pcc_js
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543)
        value_2 = _roots.keep(None)
        state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a)
        value_3 = _roots.keep(None)
        state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e)
        value_4 = _roots.keep(None)
        state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3 = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3)
        value_5 = _roots.keep(None)
        state.global_t2p_rt_browser_ports_ts_noMessages_1726__0a60f9ddb7 = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_browser_ports_ts_noMessages_1726__0a60f9ddb7)
        value_6 = _roots.keep(None)
        state.global_t2p_rt_browser_focus_ts_missing_938____398cbe536f = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_browser_focus_ts_missing_938____398cbe536f)
        value_7 = _roots.keep(False)
        state.global_t2p_rt_browser_presentation_ts_checked_8_a0fae3c28c = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_checked_8_a0fae3c28c)
        value_8 = _roots.keep(False)
        state.global_t2p_rt_browser_presentation_ts_enabled_8_385fa049d8 = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_enabled_8_385fa049d8)
        value_9 = _roots.keep(0.0)
        state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7 = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7)
        value_10 = _roots.keep(0.0)
        state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43 = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43)
        value_11 = _roots.keep('')
        state.global_t2p_rt_browser_presentation_ts_title_889_8d1c54ca53 = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_title_889_8d1c54ca53)
        value_12 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_t2p_u7432705f72_f34b7befdc(state)
        _roots.operands[-1].append(value_12)
        state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543.value = value_12
        value_13 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_t2p_u7_f74e013a0b(state)
        _roots.operands[-1].append(value_13)
        state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a.value = value_13
        value_14 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_7ff8a34d20(state)
        _roots.operands[-1].append(value_14)
        state.global_t2p_rt_css_selectors_ts_observation_717__843ef53c7e.value = value_14
        value_15 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_ad7104dfca(state)
        _roots.operands[-1].append(value_15)
        state.global_t2p_rt_css_selectors_ts_reads_2966____caa02545b3.value = value_15
        value_16 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_t2p_u7432705f727_46208650e0(state)
        _roots.operands[-1].append(value_16)
        state.global_t2p_rt_browser_ports_ts_noMessages_1726__0a60f9ddb7.value = value_16
        value_17 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_t2p_u7432705f727_90c2e33e8c(state)
        _roots.operands[-1].append(value_17)
        state.global_t2p_rt_browser_focus_ts_missing_938____398cbe536f.value = value_17
        value_18 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_3337aaf3a8(state)
        state.global_t2p_rt_browser_presentation_ts_checked_8_a0fae3c28c.value = value_18
        value_19 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_bec7407f76(state)
        state.global_t2p_rt_browser_presentation_ts_enabled_8_385fa049d8.value = value_19
        value_20 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_90c1dea0a1(state)
        state.global_t2p_rt_browser_presentation_ts_width_868_463a3dd5a7.value = value_20
        value_21 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_2a47aabc0b(state)
        state.global_t2p_rt_browser_presentation_ts_height_87_b20c98cd43.value = value_21
        value_22 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_08cc1e1ed8(state)
        state.global_t2p_rt_browser_presentation_ts_title_889_8d1c54ca53.value = value_22

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_web.runtime" in state._packages: return
        if "pcc_web.runtime" in state._package_errors: raise state._package_errors["pcc_web.runtime"]
        initialize_pcc_js(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_web.runtime"] = error
            raise
        state._packages.add("pcc_web.runtime")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "jsBrowserAsciiLower":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_f99d6a04db0c.fn_pcc_web_semantics_browser_ascii_ts_jsBro_fd8f353653(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "jsBrowserAsciiUpper":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_f99d6a04db0c.fn_pcc_web_semantics_browser_ascii_ts_jsBro_d5cf225457(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
