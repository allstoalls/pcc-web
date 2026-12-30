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
from pcc_web.runtime.units.runtime_source import browser_dom_e0c9b90fc1 as unit_557cc4ea44b0
from pcc_web.runtime.units.runtime_source import browser_events_1a0ca2265c as unit_6ae9d39a37b1
from pcc_web.runtime.units.runtime_source.browser_html_attributes_9a43781266.functions import part_d as unit_97cda5313dde
from pcc_web.runtime.units.runtime_source import browser_editable_7f2d11ad22 as unit_e40210403328
from pcc_web.runtime.units.runtime_source import browser_ports_203cbf88e5 as unit_e90ebee151f7
from pcc_web.runtime.units.public_source import browser_ascii_636d690bc1 as unit_f99d6a04db0c
from pcc_js.runtime._program import _initialize as initialize_pcc_js
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global_t2p_rt_browser_dom_ts_nodeOwners_3384____f48a2340df = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_rt_browser_dom_ts_nodeOwners_3384____f48a2340df)
        value_2 = _roots.keep(None)
        state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543 = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543)
        value_3 = _roots.keep(None)
        state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a)
        value_4 = _roots.keep(None)
        state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c)
        value_5 = _roots.keep(None)
        state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2 = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2)
        value_6 = _roots.keep(None)
        state.global_t2p_rt_browser_html_attributes_ts_sequen_36e96cf5c3 = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_browser_html_attributes_ts_sequen_36e96cf5c3)
        value_7 = _roots.keep(None)
        state.global_t2p_rt_browser_ports_ts_noMessages_1774__ce859e40cd = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_browser_ports_ts_noMessages_1774__ce859e40cd)
        value_8 = _roots.keep(None)
        state.global_t2p_rt_browser_editable_ts_realms_4272___a75663de0d = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_browser_editable_ts_realms_4272___a75663de0d)
        value_9 = _roots.keep(None)
        state.global_t2p_rt_browser_focus_ts_missing_1490____1c087482c2 = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_browser_focus_ts_missing_1490____1c087482c2)
        value_10 = _roots.keep(False)
        state.global_t2p_rt_browser_presentation_ts_checked_1_b6eca16969 = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_checked_1_b6eca16969)
        value_11 = _roots.keep(False)
        state.global_t2p_rt_browser_presentation_ts_enabled_1_b8d0c27954 = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_enabled_1_b8d0c27954)
        value_12 = _roots.keep(0.0)
        state.global_t2p_rt_browser_presentation_ts_windowWid_5298829126 = _Cell(value_12, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_windowWid_5298829126)
        value_13 = _roots.keep(0.0)
        state.global_t2p_rt_browser_presentation_ts_windowHei_5e20ebc55f = _Cell(value_13, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_windowHei_5e20ebc55f)
        value_14 = _roots.keep('')
        state.global_t2p_rt_browser_presentation_ts_title_164_2b7e2ae643 = _Cell(value_14, True)
        state._global_roots.append(state.global_t2p_rt_browser_presentation_ts_title_164_2b7e2ae643)
        value_15 = unit_557cc4ea44b0.fn_t2p_rt_browser_dom_ts_t2p_u7432705f72745_3d87bf7277(state)
        _roots.operands[-1].append(value_15)
        state.global_t2p_rt_browser_dom_ts_nodeOwners_3384____f48a2340df.value = value_15
        value_16 = unit_6ae9d39a37b1.fn_t2p_rt_browser_events_ts_t2p_u7432705f72_f34b7befdc(state)
        _roots.operands[-1].append(value_16)
        state.global_t2p_rt_browser_events_ts_noEvents_1318___b3ef19f543.value = value_16
        value_17 = unit_1724ceb56ad6.fn_t2p_rt_browser_animation_state_ts_t2p_u7_f74e013a0b(state)
        _roots.operands[-1].append(value_17)
        state.global_t2p_rt_browser_animation_state_ts_absent_72ceb42c6a.value = value_17
        value_18 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_cb29900b89(state)
        _roots.operands[-1].append(value_18)
        state.global_t2p_rt_css_selectors_ts_observation_754__5aa9bda03c.value = value_18
        value_19 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_t2p_u7432705f727_dbb36d4cdb(state)
        _roots.operands[-1].append(value_19)
        state.global_t2p_rt_css_selectors_ts_reads_4005____20c2b0b5b2.value = value_19
        value_20 = unit_97cda5313dde.fn_t2p_rt_browser_html_attributes_ts_t2p_u7_07a354a567(state)
        _roots.operands[-1].append(value_20)
        state.global_t2p_rt_browser_html_attributes_ts_sequen_36e96cf5c3.value = value_20
        value_21 = unit_e90ebee151f7.fn_t2p_rt_browser_ports_ts_t2p_u7432705f727_26809fc63d(state)
        _roots.operands[-1].append(value_21)
        state.global_t2p_rt_browser_ports_ts_noMessages_1774__ce859e40cd.value = value_21
        value_22 = unit_e40210403328.fn_t2p_rt_browser_editable_ts_t2p_u7432705f_98b5809d27(state)
        _roots.operands[-1].append(value_22)
        state.global_t2p_rt_browser_editable_ts_realms_4272___a75663de0d.value = value_22
        value_23 = unit_5194114b9483.fn_t2p_rt_browser_focus_ts_t2p_u7432705f727_8b5f410038(state)
        _roots.operands[-1].append(value_23)
        state.global_t2p_rt_browser_focus_ts_missing_1490____1c087482c2.value = value_23
        value_24 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_1adec4d501(state)
        state.global_t2p_rt_browser_presentation_ts_checked_1_b6eca16969.value = value_24
        value_25 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_276f342d19(state)
        state.global_t2p_rt_browser_presentation_ts_enabled_1_b8d0c27954.value = value_25
        value_26 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_05703b8d46(state)
        state.global_t2p_rt_browser_presentation_ts_windowWid_5298829126.value = value_26
        value_27 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_61ef7f5519(state)
        state.global_t2p_rt_browser_presentation_ts_windowHei_5e20ebc55f.value = value_27
        value_28 = unit_1fd1babd2492.fn_t2p_rt_browser_presentation_ts_t2p_u7432_640e5bf011(state)
        state.global_t2p_rt_browser_presentation_ts_title_164_2b7e2ae643.value = value_28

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
