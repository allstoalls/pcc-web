# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
def fn_t2p_rt_browser_style_ts_boxProperty_3912_4ca47e92aa(state, local_t2p_l9465_57943725ee_0) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_boxProperty_3912_4ca47e92aa"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l9465_57943725ee_0.get()
            value_3 = value_2 == "scroll-padding-top"
            value_4 = value_3
            if not value_3:
                value_5 = local_t2p_l9465_57943725ee_0.get()
                value_6 = value_5 == "scroll-padding-bottom"
                value_4 = value_6
            value_7 = value_4
            if not value_4:
                value_8 = local_t2p_l9465_57943725ee_0.get()
                value_9 = value_8 == "height"
                value_7 = value_9
            value_10 = value_7
            if not value_7:
                value_11 = local_t2p_l9465_57943725ee_0.get()
                value_12 = value_11 == "width"
                value_10 = value_12
            value_13 = value_10
            if not value_10:
                value_14 = local_t2p_l9465_57943725ee_0.get()
                value_15 = value_14 == "display"
                value_13 = value_15
            value_16 = value_13
            if not value_13:
                value_17 = local_t2p_l9465_57943725ee_0.get()
                value_18 = value_17 == "position"
                value_16 = value_18
            value_19 = value_16
            if not value_16:
                value_20 = local_t2p_l9465_57943725ee_0.get()
                value_21 = value_20 == "transform"
                value_19 = value_21
            value_22 = value_19
            if not value_19:
                value_23 = local_t2p_l9465_57943725ee_0.get()
                value_24 = value_23 == "padding"
                value_22 = value_24
            value_25 = value_22
            if not value_22:
                value_26 = local_t2p_l9465_57943725ee_0.get()
                value_27 = value_26 == "border"
                value_25 = value_27
            value_28 = value_25
            if not value_25:
                value_29 = local_t2p_l9465_57943725ee_0.get()
                value_30 = value_29 == "margin"
                value_28 = value_30
            value_31 = value_28
            if not value_28:
                value_32 = local_t2p_l9465_57943725ee_0.get()
                value_33 = value_32 == "box-sizing"
                value_31 = value_33
            value_34 = value_31
            if not value_31:
                value_35 = local_t2p_l9465_57943725ee_0.get()
                value_36 = value_35 == "top"
                value_34 = value_36
            value_37 = value_34
            if not value_34:
                value_38 = local_t2p_l9465_57943725ee_0.get()
                value_39 = value_38 == "left"
                value_37 = value_39
            value_40 = value_37
            if not value_37:
                value_41 = local_t2p_l9465_57943725ee_0.get()
                value_42 = value_41 == "max-width"
                value_40 = value_42
            value_43 = value_40
            if not value_40:
                value_44 = local_t2p_l9465_57943725ee_0.get()
                value_45 = value_44 == "max-height"
                value_43 = value_45
            value_46 = value_43
            if not value_43:
                value_47 = local_t2p_l9465_57943725ee_0.get()
                value_48 = value_47 == "min-width"
                value_46 = value_48
            value_49 = value_46
            if not value_46:
                value_50 = local_t2p_l9465_57943725ee_0.get()
                value_51 = value_50 == "min-height"
                value_49 = value_51
            value_52 = value_49
            if not value_49:
                value_53 = local_t2p_l9465_57943725ee_0.get()
                value_54 = value_53 == "padding-top"
                value_52 = value_54
            value_55 = value_52
            if not value_52:
                value_56 = local_t2p_l9465_57943725ee_0.get()
                value_57 = value_56 == "padding-right"
                value_55 = value_57
            value_58 = value_55
            if not value_55:
                value_59 = local_t2p_l9465_57943725ee_0.get()
                value_60 = value_59 == "padding-bottom"
                value_58 = value_60
            value_61 = value_58
            if not value_58:
                value_62 = local_t2p_l9465_57943725ee_0.get()
                value_63 = value_62 == "padding-left"
                value_61 = value_63
            value_64 = value_61
            if not value_61:
                value_65 = local_t2p_l9465_57943725ee_0.get()
                value_66 = value_65 == "margin-top"
                value_64 = value_66
            value_67 = value_64
            if not value_64:
                value_68 = local_t2p_l9465_57943725ee_0.get()
                value_69 = value_68 == "margin-right"
                value_67 = value_69
            value_70 = value_67
            if not value_67:
                value_71 = local_t2p_l9465_57943725ee_0.get()
                value_72 = value_71 == "margin-bottom"
                value_70 = value_72
            value_73 = value_70
            if not value_70:
                value_74 = local_t2p_l9465_57943725ee_0.get()
                value_75 = value_74 == "margin-left"
                value_73 = value_75
            value_76 = value_73
            if not value_73:
                value_77 = local_t2p_l9465_57943725ee_0.get()
                value_78 = value_77 == "border-width"
                value_76 = value_78
            _leaf_result = value_76
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l9465_57943725ee_0, _leaf_result))

_linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c = False
def fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c(state, local_t2p_l9500_c063c7650e_0, local_t2p_l9501_960679504b_1):
    "Generated function: fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c"
    global _linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c, unit_3e8550d7330a, unit_b1718dedae56
    if not _linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c:
        from pcc_web.runtime.units.runtime_source import browser_dom_metadata_43f7477cca as unit_3e8550d7330a
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        _linked_fn_t2p_rt_browser_style_ts_simpleBox_41544__e5d4486e2c = True
    with state._heap.frame(state, (local_t2p_l9500_c063c7650e_0, local_t2p_l9501_960679504b_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = unit_3e8550d7330a.fn_t2p_rt_browser_dom_metadata_ts_domScreen_5222125790(state)
                local_t2p_l9502_5a1d924043_3 = value_3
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
                value_5 = local_t2p_l9502_5a1d924043_3
                value_6 = local_t2p_l9500_c063c7650e_0.get()
                value_7 = value_5 * value_6
                value_8 = value_7 + 0.5
                local_t2p_l9503_057f2f98cb_8 = value_8
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = local_t2p_l9502_5a1d924043_3
                value_11 = local_t2p_l9501_960679504b_1.get()
                value_12 = value_10 * value_11
                value_13 = value_12 + 0.5
                local_t2p_l9504_6c085b3fbf_13 = value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_15 = local_t2p_l9500_c063c7650e_0.get()
                        value_16 = local_t2p_l9501_960679504b_1.get()
                        value_17 = local_t2p_l9500_c063c7650e_0.get()
                        value_18 = local_t2p_l9501_960679504b_1.get()
                        value_19 = local_t2p_l9500_c063c7650e_0.get()
                        value_20 = local_t2p_l9501_960679504b_1.get()
                        value_21 = local_t2p_l9503_057f2f98cb_8
                        value_22 = local_t2p_l9503_057f2f98cb_8
                        if 1.0 == 0.0:
                            value_23 = float('nan')
                        else:
                            try:
                                value_23 = math.fmod(value_22, 1.0)
                            except ValueError:
                                value_23 = float('nan')
                        value_24 = value_21 - value_23
                        value_25 = local_t2p_l9504_6c085b3fbf_13
                        value_26 = local_t2p_l9504_6c085b3fbf_13
                        if 1.0 == 0.0:
                            value_27 = float('nan')
                        else:
                            try:
                                value_27 = math.fmod(value_26, 1.0)
                            except ValueError:
                                value_27 = float('nan')
                        value_28 = value_25 - value_27
                        value_29 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_JsBrowserBox_388_a131552af1(0.0, 0.0, value_15, value_16, 0.0, 0.0, 0.0, 0.0, 0.0, value_19, value_20, value_17, value_18, value_24, value_28)
                        local_t2p_l9505_c0b136df02_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l9505_c0b136df02_29)
                    value_32 = value_31
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f = False
def fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f(state, local_t2p_l9583_e363a48c77_0):
    "Generated function: fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f"
    global _linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_jsBrowserLiveSes_2c50d5f42f = True
    with state._heap.frame(state, (local_t2p_l9583_e363a48c77_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_2 = _Vector([], 0)
                        local_t2p_l9584_22b1f10055_2 = _roots.bind(_Cell(value_2))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_4 = _roots.keep(local_t2p_l9584_22b1f10055_2)
                    value_5 = value_4
                local_t2p_l9585_0deba4ae0f_5 = _roots.bind(_Cell(value_5))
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
                value_7 = -(1.0)
                local_t2p_l9586_abce169b59_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                local_t2p_l9587_690827d62d_8 = _roots.bind(_Cell(False))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_10 = -(1.0)
                local_t2p_l9588_5c32bda406_10 = _roots.bind(_Cell(value_10))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l9589_05cfda48af_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l9589_05cfda48af_12)
                    value_15 = value_14
                local_t2p_l9590_845990521c_15 = _roots.bind(_Cell(value_15))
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
                        value_17 = _Vector([], 0)
                        local_t2p_l9591_9fe2e3b17e_17 = _roots.bind(_Cell(value_17))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_19 = _roots.keep(local_t2p_l9591_9fe2e3b17e_17)
                    value_20 = value_19
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe(state, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l9592_dcf6f2a538_22 = _roots.bind(_Cell(value_22))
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
                        value_24 = _Vector([], 0)
                        local_t2p_l9593_9122a2ac70_24 = _roots.bind(_Cell(value_24))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l9593_9122a2ac70_24)
                    value_27 = value_26
                local_t2p_l9594_3e23b157ef_27 = value_27
                _roots.scopes[-1].append(local_t2p_l9594_3e23b157ef_27)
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
                value_29 = local_t2p_l9583_e363a48c77_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _roots.keep(local_t2p_l9585_0deba4ae0f_5)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _roots.keep(local_t2p_l9586_abce169b59_7)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _roots.keep(local_t2p_l9587_690827d62d_8)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _roots.keep(local_t2p_l9588_5c32bda406_10)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _roots.keep(local_t2p_l9590_845990521c_15)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _roots.keep(local_t2p_l9592_dcf6f2a538_22)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9594_3e23b157ef_27
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture1.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture3.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture4.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture5.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture6.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture7.get()
                        value_61 = _Cell(value_60)
                        return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_62 = _roots.keep(value_45(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                _roots.operands[0].append(value_62)
                return value_62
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7(state, local_t2p_l9745_7c50ace3a6_0, local_t2p_l9746_e7eaa7a05d_1, local_t2p_l9747_103827251b_2) -> bool:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7, unit_42e4f92d4c43, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_42_b0c05be3a7 = True
    with state._heap.frame(state, (local_t2p_l9745_7c50ace3a6_0, local_t2p_l9746_e7eaa7a05d_1, local_t2p_l9747_103827251b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l9745_7c50ace3a6_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l9745_7c50ace3a6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l9747_103827251b_2.get()
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                _stmt_stack[-1].append(value_11)
                value_12 = (value_11._fields[5].get() if value_11._addressed & (1 << 5) else value_11._fields[5])
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_5, value_13)
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = (value_15._fields[6].get() if value_15._addressed & (1 << 6) else value_15._fields[6])
                _stmt_stack[-1].append(value_16)
                local_t2p_l9748_fe5f4db511_16 = value_16
                _roots.scopes[-1].append(local_t2p_l9748_fe5f4db511_16)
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
                    local_t2p_l9749_a4987a6bda_17 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_19 = local_t2p_l9749_a4987a6bda_17
                            value_20 = local_t2p_l9748_fe5f4db511_16
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            value_22 = len(value_21.cells)
                            value_23 = int(value_22) & ((1 << 64) - 1)
                            value_24 = float(value_23)
                            value_25 = value_19 < value_24
                            value_26 = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_26:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = local_t2p_l9748_fe5f4db511_16
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_29 = local_t2p_l9749_a4987a6bda_17
                                    value_30 = value_29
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
                                    local_t2p_l9750_00188bf2c8_32 = value_32
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l9745_7c50ace3a6_0.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l9750_00188bf2c8_32
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_35, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l9751_5ae3392702_38 = _roots.bind(_Cell(value_38))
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
                                    value_40 = local_t2p_l9750_00188bf2c8_32
                                    value_41 = local_t2p_l9747_103827251b_2.get()
                                    value_42 = value_40 == value_41
                                    if value_42:
                                        def value_43():
                                            nonlocal local_t2p_l9749_a4987a6bda_17, local_t2p_l9750_00188bf2c8_32
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(True)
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
                                        value_43()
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
                                    value_44 = local_t2p_l9751_5ae3392702_38.get()
                                    _stmt_stack[-1].append(value_44)
                                    if value_44 is None:
                                        raise PortableFault(1, None)
                                    value_45 = value_44.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = (value_45._fields[2].get() if value_45._addressed & (1 << 2) else value_45._fields[2])
                                    value_47 = value_46 == ""
                                    value_48 = value_47
                                    if value_47:
                                        value_49 = local_t2p_l9751_5ae3392702_38.get()
                                        _stmt_stack[-1].append(value_49)
                                        if value_49 is None:
                                            raise PortableFault(1, None)
                                        value_50 = value_49.get()
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = (value_50._fields[1].get() if value_50._addressed & (1 << 1) else value_50._fields[1])
                                        value_52 = value_51 == "#text"
                                        value_48 = value_52
                                    if value_48:
                                        def value_53():
                                            nonlocal local_t2p_l9749_a4987a6bda_17, local_t2p_l9750_00188bf2c8_32
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_54 = local_t2p_l9751_5ae3392702_38.get()
                                                            if value_54 is None:
                                                                raise PortableFault(1, None)
                                                            value_55 = value_54.get()
                                                            value_56 = (value_55._fields[4].get() if value_55._addressed & (1 << 4) else value_55._fields[4])
                                                            value_57 = value_56.encode('utf-16-le')
                                                            def value_58(raw):
                                                                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
                                                            value_59 = value_58(value_57)
                                                            local_t2p_l9752_bf661d5525_59 = _roots.bind(_Cell(value_59))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_61 = _roots.keep(local_t2p_l9752_bf661d5525_59)
                                                        value_62 = value_61
                                                    local_t2p_l9753_a594321d88_62 = value_62
                                                    _roots.scopes[-1].append(local_t2p_l9753_a594321d88_62)
                                                with _roots.heap.statement_context:
                                                    value_64 = local_t2p_l9753_a594321d88_62
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_66)
                                                    value_67 = local_t2p_l9753_a594321d88_62
                                                    if value_67 is None:
                                                        raise PortableFault(1, None)
                                                    value_68 = value_67.get()
                                                    _stmt_stack[-1].append(value_68)
                                                    value_69 = len(value_68.cells)
                                                    value_70 = int(value_69) & ((1 << 64) - 1)
                                                    value_71 = float(value_70)
                                                    value_72 = _Cell(value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_trimmed_4030____8beb3f2131(state, value_65, value_66, value_72)
                                                    value_74 = value_73 != ""
                                                    if value_74:
                                                        with _roots.heap.statement_context:
                                                            raise _Return(False)
                                                    else:
                                                        pass
                                        value_53()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l9751_5ae3392702_38.get()
                                    _stmt_stack[-1].append(value_75)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = (value_76._fields[2].get() if value_76._addressed & (1 << 2) else value_76._fields[2])
                                    value_78 = value_77 == ""
                                    value_79 = value_78
                                    if not value_78:
                                        value_80 = local_t2p_l9751_5ae3392702_38.get()
                                        _stmt_stack[-1].append(value_80)
                                        if value_80 is None:
                                            raise PortableFault(1, None)
                                        value_81 = value_80.get()
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = (value_81._fields[2].get() if value_81._addressed & (1 << 2) else value_81._fields[2])
                                        value_83 = value_82 == "head"
                                        value_79 = value_83
                                    value_84 = value_79
                                    if not value_79:
                                        value_85 = local_t2p_l9751_5ae3392702_38.get()
                                        _stmt_stack[-1].append(value_85)
                                        if value_85 is None:
                                            raise PortableFault(1, None)
                                        value_86 = value_85.get()
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = (value_86._fields[2].get() if value_86._addressed & (1 << 2) else value_86._fields[2])
                                        value_88 = value_87 == "script"
                                        value_84 = value_88
                                    value_89 = value_84
                                    if not value_84:
                                        value_90 = local_t2p_l9751_5ae3392702_38.get()
                                        _stmt_stack[-1].append(value_90)
                                        if value_90 is None:
                                            raise PortableFault(1, None)
                                        value_91 = value_90.get()
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = (value_91._fields[2].get() if value_91._addressed & (1 << 2) else value_91._fields[2])
                                        value_93 = value_92 == "style"
                                        value_89 = value_93
                                    value_94 = value_89
                                    if not value_89:
                                        value_95 = local_t2p_l9751_5ae3392702_38.get()
                                        _stmt_stack[-1].append(value_95)
                                        if value_95 is None:
                                            raise PortableFault(1, None)
                                        value_96 = value_95.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = (value_96._fields[2].get() if value_96._addressed & (1 << 2) else value_96._fields[2])
                                        value_98 = value_97 == "link"
                                        value_94 = value_98
                                    if value_94:
                                        def value_99():
                                            nonlocal local_t2p_l9749_a4987a6bda_17, local_t2p_l9750_00188bf2c8_32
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
                                        value_99()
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
                                    value_100 = local_t2p_l9746_e7eaa7a05d_1.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = local_t2p_l9750_00188bf2c8_32
                                    if value_100 is None:
                                        raise PortableFault(1, None)
                                    value_102 = value_100.invoke(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    local_t2p_l9754_03fd90a20b_102 = value_102
                                    _roots.scopes[-1].append(local_t2p_l9754_03fd90a20b_102)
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
                                    value_104 = local_t2p_l9754_03fd90a20b_102
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("position")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_105, value_106)
                                    local_t2p_l9755_0085091bf3_107 = value_107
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
                                    value_109 = local_t2p_l9755_0085091bf3_107
                                    value_110 = value_109 != "absolute"
                                    value_111 = value_110
                                    if value_110:
                                        value_112 = local_t2p_l9755_0085091bf3_107
                                        value_113 = value_112 != "fixed"
                                        value_111 = value_113
                                    value_114 = value_111
                                    if value_111:
                                        value_115 = local_t2p_l9754_03fd90a20b_102
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell("display")
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_surfaceValue_281_469a57ad57(state, value_116, value_117)
                                        value_119 = value_118 != "none"
                                        value_114 = value_119
                                    if value_114:
                                        def value_120():
                                            nonlocal local_t2p_l9749_a4987a6bda_17, local_t2p_l9750_00188bf2c8_32, local_t2p_l9755_0085091bf3_107
                                            _stmt_stack.append([])
                                            try:
                                                raise _Return(False)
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
                                        value_120()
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
                                value_121 = local_t2p_l9749_a4987a6bda_17
                                value_122 = value_121 + 1.0
                                local_t2p_l9749_a4987a6bda_17 = value_122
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
                return False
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

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d(state, local_t2p_l9818_6b23263a50_0, local_t2p_l9819_ee619ff95e_1, local_t2p_l9820_0b1b4f9b31_2, local_t2p_l9821_38939b8f45_3, local_t2p_l9822_0a37367580_4) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d, unit_71732140551d, unit_b1718dedae56, unit_ec3a391ded23
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_f as unit_ec3a391ded23
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d = True
    with state._heap.frame(state, (local_t2p_l9818_6b23263a50_0, local_t2p_l9819_ee619ff95e_1, local_t2p_l9820_0b1b4f9b31_2, local_t2p_l9821_38939b8f45_3, local_t2p_l9822_0a37367580_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l9820_0b1b4f9b31_2.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = len(value_7.cells)
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                local_t2p_l9823_ee7e238a2b_10 = value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9823_ee7e238a2b_10
                value_13 = local_t2p_l9818_6b23263a50_0.get()
                _stmt_stack[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _stmt_stack[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _stmt_stack[-1].append(value_15)
                value_16 = len(value_15.cells)
                value_17 = int(value_16) & ((1 << 64) - 1)
                value_18 = float(value_17)
                value_19 = value_12 < value_18
                value_20 = value_19
                if value_19:
                    value_21 = local_t2p_l9818_6b23263a50_0.get()
                    _stmt_stack[-1].append(value_21)
                    if value_21 is None:
                        raise PortableFault(1, None)
                    value_22 = value_21.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l9823_ee7e238a2b_10
                    value_25 = value_24
                    if math.isnan(value_25):
                        value_25 = 0
                    elif math.isinf(value_25):
                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                    else:
                        value_25 = int(value_25)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    if value_26 < 0 or value_26 >= len(value_23.cells):
                        raise PortableFault(1, None)
                    value_27 = value_23.cells[value_26].get()
                    _stmt_stack[-1].append(value_27)
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                    value_30 = local_t2p_l9822_0a37367580_4.get()
                    value_31 = value_29 == value_30
                    value_20 = value_31
                value_32 = value_20
                if value_20:
                    value_33 = local_t2p_l9818_6b23263a50_0.get()
                    _stmt_stack[-1].append(value_33)
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    _stmt_stack[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l9823_ee7e238a2b_10
                    value_37 = value_36
                    if math.isnan(value_37):
                        value_37 = 0
                    elif math.isinf(value_37):
                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                    else:
                        value_37 = int(value_37)
                    value_38 = int(value_37) & ((1 << 64) - 1)
                    if value_38 < 0 or value_38 >= len(value_35.cells):
                        raise PortableFault(1, None)
                    value_39 = value_35.cells[value_38].get()
                    _stmt_stack[-1].append(value_39)
                    if value_39 is None:
                        raise PortableFault(1, None)
                    value_40 = value_39.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                    value_42 = local_t2p_l9819_ee619ff95e_1.get()
                    value_43 = value_41 == value_42
                    value_32 = value_43
                if value_32:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l9820_0b1b4f9b31_2.get()
                        _stmt_stack[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l9818_6b23263a50_0.get()
                        _stmt_stack[-1].append(value_46)
                        if value_46 is None:
                            raise PortableFault(1, None)
                        value_47 = value_46.get()
                        _stmt_stack[-1].append(value_47)
                        if value_47 is None:
                            raise PortableFault(1, None)
                        value_48 = value_47.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l9823_ee7e238a2b_10
                        value_50 = value_49
                        if math.isnan(value_50):
                            value_50 = 0
                        elif math.isinf(value_50):
                            value_50 = ((1 << 64) - 1) if value_50 > 0 else 0
                        else:
                            value_50 = int(value_50)
                        value_51 = int(value_50) & ((1 << 64) - 1)
                        if value_51 < 0 or value_51 >= len(value_48.cells):
                            raise PortableFault(1, None)
                        value_52 = value_48.cells[value_51].get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = value_45.capacity
                        try:
                            value_45.cells.append(_Cell(value_52))
                            value_54 = len(value_45.cells)
                            value_45.capacity = value_53 if value_54 <= value_53 else max(value_54, max(1, value_53 * 2))
                            if value_45.capacity != value_53:
                                value_45.owner = object()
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
                value_55 = local_t2p_l9821_38939b8f45_3.get()
                _stmt_stack[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_55.value = True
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
                        value_56 = _Vector([], 0)
                        local_t2p_l9824_dd6e7045ee_56 = _roots.bind(_Cell(value_56))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l9824_dd6e7045ee_56)
                    value_59 = value_58
                local_t2p_l9825_c5e510cf1b_59 = value_59
                _roots.scopes[-1].append(local_t2p_l9825_c5e510cf1b_59)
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
                value_61 = local_t2p_l9822_0a37367580_4.get()
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l9819_ee619ff95e_1.get()
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l9825_c5e510cf1b_59
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0):
                    def invoke(argument1, argument2):
                        return unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _Cell(value_68)
                        return value_67(value_69)
                    return _Function(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6, invoke, clone, state._function_code(unit_71732140551d.fn_t2p_rt_browser_style_ts_t2p_static_fn_51_2218c752b6), (state, capture0,))
                value_70 = _roots.keep(value_67(value_66))
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ec3a391ded23.fn_t2p_rt_browser_style_ts_visitSurfaceShee_f15fe0f7c5(state, value_62, value_64, value_71)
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
                value_73 = local_t2p_l9820_0b1b4f9b31_2.get()
                _stmt_stack[-1].append(value_73)
                if value_73 is None:
                    raise PortableFault(1, None)
                value_74 = value_73.get()
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        value_75 = local_t2p_l9822_0a37367580_4.get()
                        value_76 = local_t2p_l9819_ee619ff95e_1.get()
                        value_77 = local_t2p_l9825_c5e510cf1b_59
                        value_78 = unit_b1718dedae56.Type_t2p_rt_browser_style_ts_LiveSheet_46276__a52ffa77e2(value_75, value_76, value_77)
                        local_t2p_l9826_488f00e1a3_78 = _roots.bind(_Cell(value_78))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_80 = _roots.keep(local_t2p_l9826_488f00e1a3_78)
                    value_81 = value_80
                value_82 = value_74.capacity
                try:
                    value_74.cells.append(_Cell(value_81))
                    value_83 = len(value_74.cells)
                    value_74.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                    if value_74.capacity != value_82:
                        value_74.owner = object()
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c(state, local_t2p_l9831_3f59564b2c_0, local_t2p_l9832_cc9003eb95_1, local_t2p_l9833_dd3cb19ec4_2, local_t2p_l9834_db2195470b_3, local_t2p_l9835_ba3e21ac3a_4, local_t2p_l9836_efc7701d6c_5, local_t2p_l9837_fbdfccd634_6, local_t2p_l9838_b5b9f5ac86_7, local_t2p_l9839_1832297d70_8):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c"
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c, unit_3aedb8bf3be5, unit_6246d272c105, unit_9c9d60352db0, unit_9d7bd3f8a7be, unit_abede5e06c06, unit_b1718dedae56, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c:
        from pcc_web.runtime.units.runtime_source import css_selectors_d42628dd6e as unit_3aedb8bf3be5
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_1 as unit_9c9d60352db0
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_9 as unit_9d7bd3f8a7be
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_3 as unit_abede5e06c06
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee import types as unit_b1718dedae56
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_51_7fe5d5407c = True
    with state._heap.frame(state, (local_t2p_l9831_3f59564b2c_0, local_t2p_l9832_cc9003eb95_1, local_t2p_l9833_dd3cb19ec4_2, local_t2p_l9834_db2195470b_3, local_t2p_l9835_ba3e21ac3a_4, local_t2p_l9836_efc7701d6c_5, local_t2p_l9837_fbdfccd634_6, local_t2p_l9838_b5b9f5ac86_7, local_t2p_l9839_1832297d70_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l9833_dd3cb19ec4_2.get()
                _stmt_stack[-1].append(value_10)
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = local_t2p_l9831_3f59564b2c_0.get()
                _stmt_stack[-1].append(value_12)
                if value_12 is None:
                    raise PortableFault(1, None)
                value_13 = value_12.get()
                _stmt_stack[-1].append(value_13)
                value_14 = (value_13._fields[4].get() if value_13._addressed & (1 << 4) else value_13._fields[4])
                value_15 = value_11 == value_14
                value_16 = value_15
                if value_15:
                    value_17 = local_t2p_l9834_db2195470b_3.get()
                    _stmt_stack[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    value_19 = local_t2p_l9839_1832297d70_8.get()
                    value_20 = value_18 == value_19
                    value_16 = value_20
                value_21 = value_16
                if value_16:
                    value_22 = local_t2p_l9836_efc7701d6c_5.get()
                    _stmt_stack[-1].append(value_22)
                    if value_22 is None:
                        raise PortableFault(1, None)
                    value_23 = value_22.get()
                    _stmt_stack[-1].append(value_23)
                    if value_23 is None:
                        raise PortableFault(1, None)
                    value_24 = value_23.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = len(value_24.cells)
                    value_26 = int(value_25) & ((1 << 64) - 1)
                    value_27 = float(value_26)
                    value_28 = local_t2p_l9831_3f59564b2c_0.get()
                    _stmt_stack[-1].append(value_28)
                    if value_28 is None:
                        raise PortableFault(1, None)
                    value_29 = value_28.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                    _stmt_stack[-1].append(value_30)
                    if value_30 is None:
                        raise PortableFault(1, None)
                    value_31 = value_30.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = len(value_31.cells)
                    value_33 = int(value_32) & ((1 << 64) - 1)
                    value_34 = float(value_33)
                    value_35 = value_27 == value_34
                    value_21 = value_35
                if value_21:
                    try:
                        value_36 = local_t2p_l9836_efc7701d6c_5.get()
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36.get()
                        _roots.operands[0].append(value_37)
                        return value_37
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
                        value_38 = _Vector([], 0)
                        local_t2p_l9840_dcffd256a3_38 = _roots.bind(_Cell(value_38))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = _roots.keep(local_t2p_l9840_dcffd256a3_38)
                    value_41 = value_40
                local_t2p_l9841_ce8901390e_41 = value_41
                _roots.scopes[-1].append(local_t2p_l9841_ce8901390e_41)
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
                value_43 = local_t2p_l9833_dd3cb19ec4_2.get()
                _stmt_stack[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                value_45 = value_44 < 0.0
                value_46 = value_45
                if not value_45:
                    value_47 = local_t2p_l9834_db2195470b_3.get()
                    _stmt_stack[-1].append(value_47)
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47.get()
                    value_49 = local_t2p_l9839_1832297d70_8.get()
                    value_50 = value_48 != value_49
                    value_46 = value_50
                value_51 = value_46
                if not value_46:
                    value_52 = local_t2p_l9836_efc7701d6c_5.get()
                    _stmt_stack[-1].append(value_52)
                    if value_52 is None:
                        raise PortableFault(1, None)
                    value_53 = value_52.get()
                    _stmt_stack[-1].append(value_53)
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53.get()
                    _stmt_stack[-1].append(value_54)
                    value_55 = len(value_54.cells)
                    value_56 = int(value_55) & ((1 << 64) - 1)
                    value_57 = float(value_56)
                    value_58 = local_t2p_l9831_3f59564b2c_0.get()
                    _stmt_stack[-1].append(value_58)
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58.get()
                    _stmt_stack[-1].append(value_59)
                    value_60 = (value_59._fields[1].get() if value_59._addressed & (1 << 1) else value_59._fields[1])
                    _stmt_stack[-1].append(value_60)
                    if value_60 is None:
                        raise PortableFault(1, None)
                    value_61 = value_60.get()
                    _stmt_stack[-1].append(value_61)
                    value_62 = len(value_61.cells)
                    value_63 = int(value_62) & ((1 << 64) - 1)
                    value_64 = float(value_63)
                    value_65 = value_57 > value_64
                    value_51 = value_65
                local_t2p_l9842_d6ab72676a_65 = _roots.bind(_Cell(value_51))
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
                value_67 = local_t2p_l9831_3f59564b2c_0.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l9832_cc9003eb95_1.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l9839_1832297d70_8.get()
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l9841_ce8901390e_41
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _roots.keep(local_t2p_l9842_d6ab72676a_65)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                def value_77(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_78 = capture0.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture1.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture2.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture3.get()
                        value_85 = _Cell(value_84)
                        return value_77(value_79, value_81, value_83, value_85)
                    return _Function(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d, invoke, clone, state._function_code(fn_t2p_rt_browser_style_ts_t2p_static_fn_51_41c5c9c71d), (state, capture0, capture1, capture2, capture3,))
                value_86 = _roots.keep(value_77(value_70, value_72, value_74, value_76))
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_9d7bd3f8a7be.fn_t2p_rt_browser_style_ts_visitSheetSource_806d03962d(state, value_68, value_87)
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
                value_89 = local_t2p_l9841_ce8901390e_41
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _stmt_stack[-1].append(value_90)
                value_91 = len(value_90.cells)
                value_92 = int(value_91) & ((1 << 64) - 1)
                value_93 = float(value_92)
                value_94 = local_t2p_l9832_cc9003eb95_1.get()
                _stmt_stack[-1].append(value_94)
                if value_94 is None:
                    raise PortableFault(1, None)
                value_95 = value_94.get()
                _stmt_stack[-1].append(value_95)
                if value_95 is None:
                    raise PortableFault(1, None)
                value_96 = value_95.get()
                _stmt_stack[-1].append(value_96)
                value_97 = len(value_96.cells)
                value_98 = int(value_97) & ((1 << 64) - 1)
                value_99 = float(value_98)
                value_100 = value_93 != value_99
                if value_100:
                    try:
                        local_t2p_l9842_d6ab72676a_65.value = True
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
                value_101 = local_t2p_l9842_d6ab72676a_65.get()
                if value_101:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l9837_fbdfccd634_6.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = local_t2p_l9841_ce8901390e_41
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_sheetIndex_46591_d6bede91fe(state, value_104)
                        _stmt_stack[-1].append(value_105)
                        if value_102 is None:
                            raise PortableFault(1, None)
                        value_102.value = value_105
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
                        value_106 = _Vector([], 0)
                        local_t2p_l9843_7f6838b41c_106 = _roots.bind(_Cell(value_106))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_108 = _roots.keep(local_t2p_l9843_7f6838b41c_106)
                    value_109 = value_108
                local_t2p_l9844_df3aafbe3d_109 = _roots.bind(_Cell(value_109))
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
                        value_111 = _Vector([], 0)
                        local_t2p_l9845_196fd9023a_111 = _roots.bind(_Cell(value_111))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = _roots.keep(local_t2p_l9845_196fd9023a_111)
                    value_114 = value_113
                local_t2p_l9846_112bc6e342_114 = value_114
                _roots.scopes[-1].append(local_t2p_l9846_112bc6e342_114)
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
                    local_t2p_l9847_90b9f3d588_115 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_117 = local_t2p_l9847_90b9f3d588_115
                            value_118 = local_t2p_l9831_3f59564b2c_0.get()
                            if value_118 is None:
                                raise PortableFault(1, None)
                            value_119 = value_118.get()
                            value_120 = (value_119._fields[1].get() if value_119._addressed & (1 << 1) else value_119._fields[1])
                            if value_120 is None:
                                raise PortableFault(1, None)
                            value_121 = value_120.get()
                            value_122 = len(value_121.cells)
                            value_123 = int(value_122) & ((1 << 64) - 1)
                            value_124 = float(value_123)
                            value_125 = value_117 < value_124
                            value_126 = value_125
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_126:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_127 = local_t2p_l9831_3f59564b2c_0.get()
                                    if value_127 is None:
                                        raise PortableFault(1, None)
                                    value_128 = value_127.get()
                                    value_129 = (value_128._fields[1].get() if value_128._addressed & (1 << 1) else value_128._fields[1])
                                    if value_129 is None:
                                        raise PortableFault(1, None)
                                    value_130 = value_129.get()
                                    value_131 = local_t2p_l9847_90b9f3d588_115
                                    value_132 = value_131
                                    if math.isnan(value_132):
                                        value_132 = 0
                                    elif math.isinf(value_132):
                                        value_132 = ((1 << 64) - 1) if value_132 > 0 else 0
                                    else:
                                        value_132 = int(value_132)
                                    value_133 = int(value_132) & ((1 << 64) - 1)
                                    if value_133 < 0 or value_133 >= len(value_130.cells):
                                        raise PortableFault(1, None)
                                    value_134 = value_130.cells[value_133].get()
                                    local_t2p_l9848_493c6b1c17_134 = _roots.bind(_Cell(value_134))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_136 = local_t2p_l9847_90b9f3d588_115
                                    value_137 = local_t2p_l9838_b5b9f5ac86_7.get()
                                    if value_137 is None:
                                        raise PortableFault(1, None)
                                    value_138 = value_137.get()
                                    value_139 = len(value_138.cells)
                                    value_140 = int(value_139) & ((1 << 64) - 1)
                                    value_141 = float(value_140)
                                    value_142 = value_136 >= value_141
                                    local_t2p_l9849_6110214eb7_142 = value_142
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_144 = local_t2p_l9849_6110214eb7_142
                                    value_145 = value_144
                                    if not value_144:
                                        value_146 = local_t2p_l9835_ba3e21ac3a_4.get()
                                        _stmt_stack[-1].append(value_146)
                                        if value_146 is None:
                                            raise PortableFault(1, None)
                                        value_147 = value_146.get()
                                        value_148 = local_t2p_l9831_3f59564b2c_0.get()
                                        _stmt_stack[-1].append(value_148)
                                        if value_148 is None:
                                            raise PortableFault(1, None)
                                        value_149 = value_148.get()
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = (value_149._fields[5].get() if value_149._addressed & (1 << 5) else value_149._fields[5])
                                        value_151 = value_147 != value_150
                                        value_145 = value_151
                                    if value_145:
                                        value_153 = local_t2p_l9831_3f59564b2c_0.get()
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = _Cell(value_153)
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = local_t2p_l9847_90b9f3d588_115
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = unit_9c9d60352db0.fn_t2p_rt_browser_style_ts_emptySubject_505_8fcdee5154(state, value_154, value_156)
                                        value_152 = value_157
                                    else:
                                        value_158 = local_t2p_l9838_b5b9f5ac86_7.get()
                                        _stmt_stack[-1].append(value_158)
                                        if value_158 is None:
                                            raise PortableFault(1, None)
                                        value_159 = value_158.get()
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = local_t2p_l9847_90b9f3d588_115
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
                                        _stmt_stack[-1].append(value_163)
                                        if value_163 is None:
                                            raise PortableFault(1, None)
                                        value_164 = value_163.get()
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = (value_164._fields[1].get() if value_164._addressed & (1 << 1) else value_164._fields[1])
                                        value_152 = value_165
                                    local_t2p_l9850_12c36a68f2_165 = value_152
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
                                    value_167 = local_t2p_l9842_d6ab72676a_65.get()
                                    value_168 = value_167
                                    if not value_167:
                                        value_169 = local_t2p_l9849_6110214eb7_142
                                        value_168 = value_169
                                    value_170 = value_168
                                    if not value_168:
                                        value_171 = local_t2p_l9838_b5b9f5ac86_7.get()
                                        _stmt_stack[-1].append(value_171)
                                        if value_171 is None:
                                            raise PortableFault(1, None)
                                        value_172 = value_171.get()
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = local_t2p_l9847_90b9f3d588_115
                                        value_174 = value_173
                                        if math.isnan(value_174):
                                            value_174 = 0
                                        elif math.isinf(value_174):
                                            value_174 = ((1 << 64) - 1) if value_174 > 0 else 0
                                        else:
                                            value_174 = int(value_174)
                                        value_175 = int(value_174) & ((1 << 64) - 1)
                                        if value_175 < 0 or value_175 >= len(value_172.cells):
                                            raise PortableFault(1, None)
                                        value_176 = value_172.cells[value_175].get()
                                        _stmt_stack[-1].append(value_176)
                                        if value_176 is None:
                                            raise PortableFault(1, None)
                                        value_177 = value_176.get()
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                                        value_179 = local_t2p_l9848_493c6b1c17_134.get()
                                        _stmt_stack[-1].append(value_179)
                                        if value_179 is None:
                                            raise PortableFault(1, None)
                                        value_180 = value_179.get()
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = (value_180._fields[5].get() if value_180._addressed & (1 << 5) else value_180._fields[5])
                                        value_182 = value_178 != value_181
                                        value_170 = value_182
                                    value_183 = value_170
                                    if not value_170:
                                        value_184 = local_t2p_l9838_b5b9f5ac86_7.get()
                                        _stmt_stack[-1].append(value_184)
                                        if value_184 is None:
                                            raise PortableFault(1, None)
                                        value_185 = value_184.get()
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = local_t2p_l9847_90b9f3d588_115
                                        value_187 = value_186
                                        if math.isnan(value_187):
                                            value_187 = 0
                                        elif math.isinf(value_187):
                                            value_187 = ((1 << 64) - 1) if value_187 > 0 else 0
                                        else:
                                            value_187 = int(value_187)
                                        value_188 = int(value_187) & ((1 << 64) - 1)
                                        if value_188 < 0 or value_188 >= len(value_185.cells):
                                            raise PortableFault(1, None)
                                        value_189 = value_185.cells[value_188].get()
                                        _stmt_stack[-1].append(value_189)
                                        if value_189 is None:
                                            raise PortableFault(1, None)
                                        value_190 = value_189.get()
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = (value_190._fields[1].get() if value_190._addressed & (1 << 1) else value_190._fields[1])
                                        value_192 = local_t2p_l9850_12c36a68f2_165
                                        value_193 = value_191 != value_192
                                        value_183 = value_193
                                    value_194 = value_183
                                    if not value_183:
                                        value_195 = local_t2p_l9835_ba3e21ac3a_4.get()
                                        _stmt_stack[-1].append(value_195)
                                        if value_195 is None:
                                            raise PortableFault(1, None)
                                        value_196 = value_195.get()
                                        value_197 = local_t2p_l9831_3f59564b2c_0.get()
                                        _stmt_stack[-1].append(value_197)
                                        if value_197 is None:
                                            raise PortableFault(1, None)
                                        value_198 = value_197.get()
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = (value_198._fields[5].get() if value_198._addressed & (1 << 5) else value_198._fields[5])
                                        value_200 = value_196 != value_199
                                        value_201 = value_200
                                        if value_200:
                                            value_202 = local_t2p_l9848_493c6b1c17_134.get()
                                            _stmt_stack[-1].append(value_202)
                                            if value_202 is None:
                                                raise PortableFault(1, None)
                                            value_203 = value_202.get()
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = (value_203._fields[2].get() if value_203._addressed & (1 << 2) else value_203._fields[2])
                                            value_205 = value_204 == "fieldset"
                                            value_201 = value_205
                                        value_194 = value_201
                                    local_t2p_l9851_1b407468ca_205 = value_194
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
                                    value_207 = local_t2p_l9846_112bc6e342_114
                                    if value_207 is None:
                                        raise PortableFault(1, None)
                                    value_208 = value_207.get()
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = local_t2p_l9851_1b407468ca_205
                                    value_210 = value_208.capacity
                                    try:
                                        value_208.cells.append(_Cell(value_209))
                                        value_211 = len(value_208.cells)
                                        value_208.capacity = value_210 if value_211 <= value_210 else max(value_211, max(1, value_210 * 2))
                                        if value_208.capacity != value_210:
                                            value_208.owner = object()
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
                                with _roots.heap.statement_context:
                                    value_212 = local_t2p_l9849_6110214eb7_142
                                    if value_212:
                                        def value_213():
                                            nonlocal local_t2p_l9847_90b9f3d588_115, local_t2p_l9849_6110214eb7_142, local_t2p_l9850_12c36a68f2_165, local_t2p_l9851_1b407468ca_205
                                            with _roots.heap.statement_context:
                                                value_214 = local_t2p_l9838_b5b9f5ac86_7.get()
                                                _stmt_stack[-1].append(value_214)
                                                if value_214 is None:
                                                    raise PortableFault(1, None)
                                                value_215 = value_214.get()
                                                _stmt_stack[-1].append(value_215)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_216 = local_t2p_l9848_493c6b1c17_134.get()
                                                        _stmt_stack[-1].append(value_216)
                                                        if value_216 is None:
                                                            raise PortableFault(1, None)
                                                        value_217 = value_216.get()
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = (value_217._fields[5].get() if value_217._addressed & (1 << 5) else value_217._fields[5])
                                                        value_219 = local_t2p_l9850_12c36a68f2_165
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_220 = _Vector([], 0)
                                                                local_t2p_l9852_d642835d17_220 = _roots.bind(_Cell(value_220))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_222 = _roots.keep(local_t2p_l9852_d642835d17_220)
                                                            value_223 = value_222
                                                        value_224 = _roots.keep(unit_b1718dedae56.Type_t2p_rt_browser_style_ts_LiveSubject_4651_123db04ef7(value_218, value_219, value_223))
                                                        local_t2p_l9853_429cb3b35f_224 = _roots.bind(_Cell(value_224))
                                                    value_226 = _roots.keep(local_t2p_l9853_429cb3b35f_224)
                                                    value_227 = value_226
                                                value_228 = value_215.capacity
                                                try:
                                                    value_215.cells.append(_Cell(value_227))
                                                    value_229 = len(value_215.cells)
                                                    value_215.capacity = value_228 if value_229 <= value_228 else max(value_229, max(1, value_228 * 2))
                                                    if value_215.capacity != value_228:
                                                        value_215.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_213()
                                    else:
                                        def value_230():
                                            nonlocal local_t2p_l9847_90b9f3d588_115, local_t2p_l9849_6110214eb7_142, local_t2p_l9850_12c36a68f2_165, local_t2p_l9851_1b407468ca_205
                                            with _roots.heap.statement_context:
                                                value_231 = local_t2p_l9851_1b407468ca_205
                                                if value_231:
                                                    try:
                                                        value_232 = None
                                                        try:
                                                            value_234 = local_t2p_l9838_b5b9f5ac86_7.get()
                                                            if value_234 is None:
                                                                raise PortableFault(1, None)
                                                            value_235 = value_234.get()
                                                            value_236 = local_t2p_l9847_90b9f3d588_115
                                                            value_237 = value_236
                                                            if math.isnan(value_237):
                                                                value_237 = 0
                                                            elif math.isinf(value_237):
                                                                value_237 = ((1 << 64) - 1) if value_237 > 0 else 0
                                                            else:
                                                                value_237 = int(value_237)
                                                            value_238 = int(value_237) & ((1 << 64) - 1)
                                                            if value_238 < 0 or value_238 >= len(value_235.cells):
                                                                raise PortableFault(1, None)
                                                            value_239 = value_235.cells[value_238].get()
                                                            if value_239 is None:
                                                                raise PortableFault(1, None)
                                                            value_240 = value_239.get()
                                                            value_233 = value_240
                                                        except PortableFault as value_241:
                                                            value_232 = value_241
                                                            value_233 = None
                                                        value_242 = local_t2p_l9848_493c6b1c17_134.get()
                                                        if value_242 is None:
                                                            raise PortableFault(1, None)
                                                        value_243 = value_242.get()
                                                        value_244 = (value_243._fields[5].get() if value_243._addressed & (1 << 5) else value_243._fields[5])
                                                        if value_232 is not None:
                                                            raise value_232
                                                        value_233._cell(0).value = value_244
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    try:
                                                        value_245 = None
                                                        try:
                                                            value_247 = local_t2p_l9838_b5b9f5ac86_7.get()
                                                            if value_247 is None:
                                                                raise PortableFault(1, None)
                                                            value_248 = value_247.get()
                                                            value_249 = local_t2p_l9847_90b9f3d588_115
                                                            value_250 = value_249
                                                            if math.isnan(value_250):
                                                                value_250 = 0
                                                            elif math.isinf(value_250):
                                                                value_250 = ((1 << 64) - 1) if value_250 > 0 else 0
                                                            else:
                                                                value_250 = int(value_250)
                                                            value_251 = int(value_250) & ((1 << 64) - 1)
                                                            if value_251 < 0 or value_251 >= len(value_248.cells):
                                                                raise PortableFault(1, None)
                                                            value_252 = value_248.cells[value_251].get()
                                                            if value_252 is None:
                                                                raise PortableFault(1, None)
                                                            value_253 = value_252.get()
                                                            value_246 = value_253
                                                        except PortableFault as value_254:
                                                            value_245 = value_254
                                                            value_246 = None
                                                        value_255 = local_t2p_l9850_12c36a68f2_165
                                                        if value_245 is not None:
                                                            raise value_245
                                                        value_246._cell(1).value = value_255
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                        value_230()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_256 = local_t2p_l9847_90b9f3d588_115
                                value_257 = value_256 + 1.0
                                local_t2p_l9847_90b9f3d588_115 = value_257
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
                    local_t2p_l9854_202f1a9271_257 = 0.0
                finally:
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_259 = local_t2p_l9854_202f1a9271_257
                            value_260 = local_t2p_l9831_3f59564b2c_0.get()
                            if value_260 is None:
                                raise PortableFault(1, None)
                            value_261 = value_260.get()
                            value_262 = (value_261._fields[1].get() if value_261._addressed & (1 << 1) else value_261._fields[1])
                            if value_262 is None:
                                raise PortableFault(1, None)
                            value_263 = value_262.get()
                            value_264 = len(value_263.cells)
                            value_265 = int(value_264) & ((1 << 64) - 1)
                            value_266 = float(value_265)
                            value_267 = value_259 < value_266
                            value_268 = value_267
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_268:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_269 = local_t2p_l9831_3f59564b2c_0.get()
                                    _stmt_stack[-1].append(value_269)
                                    if value_269 is None:
                                        raise PortableFault(1, None)
                                    value_270 = value_269.get()
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = (value_270._fields[1].get() if value_270._addressed & (1 << 1) else value_270._fields[1])
                                    _stmt_stack[-1].append(value_271)
                                    if value_271 is None:
                                        raise PortableFault(1, None)
                                    value_272 = value_271.get()
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = local_t2p_l9854_202f1a9271_257
                                    value_274 = value_273
                                    if math.isnan(value_274):
                                        value_274 = 0
                                    elif math.isinf(value_274):
                                        value_274 = ((1 << 64) - 1) if value_274 > 0 else 0
                                    else:
                                        value_274 = int(value_274)
                                    value_275 = int(value_274) & ((1 << 64) - 1)
                                    if value_275 < 0 or value_275 >= len(value_272.cells):
                                        raise PortableFault(1, None)
                                    value_276 = value_272.cells[value_275].get()
                                    _stmt_stack[-1].append(value_276)
                                    if value_276 is None:
                                        raise PortableFault(1, None)
                                    value_277 = value_276.get()
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = (value_277._fields[2].get() if value_277._addressed & (1 << 2) else value_277._fields[2])
                                    value_279 = value_278 == ""
                                    if value_279:
                                        def value_280():
                                            nonlocal local_t2p_l9854_202f1a9271_257
                                            with _roots.heap.statement_context:
                                                value_281 = local_t2p_l9844_df3aafbe3d_109.get()
                                                _stmt_stack[-1].append(value_281)
                                                if value_281 is None:
                                                    raise PortableFault(1, None)
                                                value_282 = value_281.get()
                                                _stmt_stack[-1].append(value_282)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_283 = _Vector([], 0)
                                                        local_t2p_l9855_5ab6f4779d_283 = _roots.bind(_Cell(value_283))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_285 = _roots.keep(local_t2p_l9855_5ab6f4779d_283)
                                                    value_286 = value_285
                                                value_287 = value_282.capacity
                                                try:
                                                    value_282.cells.append(_Cell(value_286))
                                                    value_288 = len(value_282.cells)
                                                    value_282.capacity = value_287 if value_288 <= value_287 else max(value_288, max(1, value_287 * 2))
                                                    if value_282.capacity != value_287:
                                                        value_282.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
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
                                        value_280()
                                    else:
                                        pass
                                try:
                                    value_289 = local_t2p_l9854_202f1a9271_257
                                    local_t2p_l9856_d5663f431d_289 = value_289
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_291 = local_t2p_l9856_d5663f431d_289
                                            value_292 = value_291 >= 0.0
                                            value_293 = value_292
                                            if value_292:
                                                value_294 = local_t2p_l9846_112bc6e342_114
                                                if value_294 is None:
                                                    raise PortableFault(1, None)
                                                value_295 = value_294.get()
                                                value_296 = local_t2p_l9856_d5663f431d_289
                                                value_297 = value_296
                                                if math.isnan(value_297):
                                                    value_297 = 0
                                                elif math.isinf(value_297):
                                                    value_297 = ((1 << 64) - 1) if value_297 > 0 else 0
                                                else:
                                                    value_297 = int(value_297)
                                                value_298 = int(value_297) & ((1 << 64) - 1)
                                                if value_298 < 0 or value_298 >= len(value_295.cells):
                                                    raise PortableFault(1, None)
                                                value_299 = value_295.cells[value_298].get()
                                                value_300 = not (value_299)
                                                value_293 = value_300
                                            value_301 = value_293
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_301:
                                            break
                                        try:
                                            def value_302():
                                                nonlocal local_t2p_l9854_202f1a9271_257, local_t2p_l9856_d5663f431d_289
                                                try:
                                                    value_303 = local_t2p_l9831_3f59564b2c_0.get()
                                                    if value_303 is None:
                                                        raise PortableFault(1, None)
                                                    value_304 = value_303.get()
                                                    value_305 = (value_304._fields[1].get() if value_304._addressed & (1 << 1) else value_304._fields[1])
                                                    if value_305 is None:
                                                        raise PortableFault(1, None)
                                                    value_306 = value_305.get()
                                                    value_307 = local_t2p_l9856_d5663f431d_289
                                                    value_308 = value_307
                                                    if math.isnan(value_308):
                                                        value_308 = 0
                                                    elif math.isinf(value_308):
                                                        value_308 = ((1 << 64) - 1) if value_308 > 0 else 0
                                                    else:
                                                        value_308 = int(value_308)
                                                    value_309 = int(value_308) & ((1 << 64) - 1)
                                                    if value_309 < 0 or value_309 >= len(value_306.cells):
                                                        raise PortableFault(1, None)
                                                    value_310 = value_306.cells[value_309].get()
                                                    if value_310 is None:
                                                        raise PortableFault(1, None)
                                                    value_311 = value_310.get()
                                                    value_312 = (value_311._fields[5].get() if value_311._addressed & (1 << 5) else value_311._fields[5])
                                                    local_t2p_l9856_d5663f431d_289 = value_312
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_302()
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
                                    value_313 = local_t2p_l9856_d5663f431d_289
                                    value_314 = value_313 >= 0.0
                                    value_315 = value_314
                                    if not value_314:
                                        value_316 = local_t2p_l9831_3f59564b2c_0.get()
                                        _stmt_stack[-1].append(value_316)
                                        if value_316 is None:
                                            raise PortableFault(1, None)
                                        value_317 = value_316.get()
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = (value_317._fields[1].get() if value_317._addressed & (1 << 1) else value_317._fields[1])
                                        _stmt_stack[-1].append(value_318)
                                        if value_318 is None:
                                            raise PortableFault(1, None)
                                        value_319 = value_318.get()
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = local_t2p_l9854_202f1a9271_257
                                        value_321 = value_320
                                        if math.isnan(value_321):
                                            value_321 = 0
                                        elif math.isinf(value_321):
                                            value_321 = ((1 << 64) - 1) if value_321 > 0 else 0
                                        else:
                                            value_321 = int(value_321)
                                        value_322 = int(value_321) & ((1 << 64) - 1)
                                        if value_322 < 0 or value_322 >= len(value_319.cells):
                                            raise PortableFault(1, None)
                                        value_323 = value_319.cells[value_322].get()
                                        _stmt_stack[-1].append(value_323)
                                        if value_323 is None:
                                            raise PortableFault(1, None)
                                        value_324 = value_323.get()
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = (value_324._fields[7].get() if value_324._addressed & (1 << 7) else value_324._fields[7])
                                        value_326 = local_t2p_l9833_dd3cb19ec4_2.get()
                                        _stmt_stack[-1].append(value_326)
                                        if value_326 is None:
                                            raise PortableFault(1, None)
                                        value_327 = value_326.get()
                                        value_328 = value_325 > value_327
                                        value_315 = value_328
                                    local_t2p_l9857_f3993768dc_328 = value_315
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
                                    value_330 = local_t2p_l9838_b5b9f5ac86_7.get()
                                    if value_330 is None:
                                        raise PortableFault(1, None)
                                    value_331 = value_330.get()
                                    value_332 = local_t2p_l9854_202f1a9271_257
                                    value_333 = value_332
                                    if math.isnan(value_333):
                                        value_333 = 0
                                    elif math.isinf(value_333):
                                        value_333 = ((1 << 64) - 1) if value_333 > 0 else 0
                                    else:
                                        value_333 = int(value_333)
                                    value_334 = int(value_333) & ((1 << 64) - 1)
                                    if value_334 < 0 or value_334 >= len(value_331.cells):
                                        raise PortableFault(1, None)
                                    value_335 = value_331.cells[value_334].get()
                                    if value_335 is None:
                                        raise PortableFault(1, None)
                                    value_336 = value_335.get()
                                    value_337 = (value_336._fields[2].get() if value_336._addressed & (1 << 2) else value_336._fields[2])
                                    local_t2p_l9858_73fa7fdb4c_337 = _roots.bind(_Cell(value_337))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l9859_236d66f35f_338 = 0.0
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_340 = local_t2p_l9857_f3993768dc_328
                                                value_341 = not (value_340)
                                                value_342 = value_341
                                                if value_341:
                                                    value_343 = local_t2p_l9859_236d66f35f_338
                                                    value_344 = local_t2p_l9858_73fa7fdb4c_337.get()
                                                    if value_344 is None:
                                                        raise PortableFault(1, None)
                                                    value_345 = value_344.get()
                                                    value_346 = len(value_345.cells)
                                                    value_347 = int(value_346) & ((1 << 64) - 1)
                                                    value_348 = float(value_347)
                                                    value_349 = value_343 < value_348
                                                    value_342 = value_349
                                                value_350 = value_342
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_350:
                                                break
                                            try:
                                                def value_351():
                                                    nonlocal local_t2p_l9854_202f1a9271_257, local_t2p_l9856_d5663f431d_289, local_t2p_l9857_f3993768dc_328, local_t2p_l9859_236d66f35f_338
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_352 = local_t2p_l9858_73fa7fdb4c_337.get()
                                                            if value_352 is None:
                                                                raise PortableFault(1, None)
                                                            value_353 = value_352.get()
                                                            value_354 = local_t2p_l9859_236d66f35f_338
                                                            value_355 = value_354
                                                            if math.isnan(value_355):
                                                                value_355 = 0
                                                            elif math.isinf(value_355):
                                                                value_355 = ((1 << 64) - 1) if value_355 > 0 else 0
                                                            else:
                                                                value_355 = int(value_355)
                                                            value_356 = int(value_355) & ((1 << 64) - 1)
                                                            if value_356 < 0 or value_356 >= len(value_353.cells):
                                                                raise PortableFault(1, None)
                                                            value_357 = value_353.cells[value_356].get()
                                                            local_t2p_l9860_b3fce30766_357 = value_357
                                                            _roots.scopes[-1].append(local_t2p_l9860_b3fce30766_357)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_359 = local_t2p_l9831_3f59564b2c_0.get()
                                                            _stmt_stack[-1].append(value_359)
                                                            if value_359 is None:
                                                                raise PortableFault(1, None)
                                                            value_360 = value_359.get()
                                                            _stmt_stack[-1].append(value_360)
                                                            value_361 = (value_360._fields[1].get() if value_360._addressed & (1 << 1) else value_360._fields[1])
                                                            _stmt_stack[-1].append(value_361)
                                                            if value_361 is None:
                                                                raise PortableFault(1, None)
                                                            value_362 = value_361.get()
                                                            _stmt_stack[-1].append(value_362)
                                                            value_363 = local_t2p_l9860_b3fce30766_357
                                                            if value_363 is None:
                                                                raise PortableFault(1, None)
                                                            value_364 = value_363.get()
                                                            _stmt_stack[-1].append(value_364)
                                                            value_365 = (value_364._fields[0].get() if value_364._addressed & (1 << 0) else value_364._fields[0])
                                                            value_366 = value_365
                                                            if math.isnan(value_366):
                                                                value_366 = 0
                                                            elif math.isinf(value_366):
                                                                value_366 = ((1 << 64) - 1) if value_366 > 0 else 0
                                                            else:
                                                                value_366 = int(value_366)
                                                            value_367 = int(value_366) & ((1 << 64) - 1)
                                                            if value_367 < 0 or value_367 >= len(value_362.cells):
                                                                raise PortableFault(1, None)
                                                            value_368 = value_362.cells[value_367].get()
                                                            _stmt_stack[-1].append(value_368)
                                                            if value_368 is None:
                                                                raise PortableFault(1, None)
                                                            value_369 = value_368.get()
                                                            _stmt_stack[-1].append(value_369)
                                                            value_370 = (value_369._fields[7].get() if value_369._addressed & (1 << 7) else value_369._fields[7])
                                                            value_371 = local_t2p_l9833_dd3cb19ec4_2.get()
                                                            _stmt_stack[-1].append(value_371)
                                                            if value_371 is None:
                                                                raise PortableFault(1, None)
                                                            value_372 = value_371.get()
                                                            value_373 = value_370 > value_372
                                                            value_374 = value_373
                                                            if value_373:
                                                                value_375 = local_t2p_l9831_3f59564b2c_0.get()
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = _Cell(value_375)
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = local_t2p_l9860_b3fce30766_357
                                                                if value_377 is None:
                                                                    raise PortableFault(1, None)
                                                                value_378 = value_377.get()
                                                                _stmt_stack[-1].append(value_378)
                                                                value_379 = (value_378._fields[0].get() if value_378._addressed & (1 << 0) else value_378._fields[0])
                                                                value_380 = _Cell(value_379)
                                                                _stmt_stack[-1].append(value_380)
                                                                value_381 = local_t2p_l9860_b3fce30766_357
                                                                if value_381 is None:
                                                                    raise PortableFault(1, None)
                                                                value_382 = value_381.get()
                                                                _stmt_stack[-1].append(value_382)
                                                                value_383 = (value_382._fields[1].get() if value_382._addressed & (1 << 1) else value_382._fields[1])
                                                                value_384 = _Cell(value_383)
                                                                _stmt_stack[-1].append(value_384)
                                                                value_385 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomAttributeRev_3abf667d6b(state, value_376, value_380, value_384)
                                                                value_386 = local_t2p_l9860_b3fce30766_357
                                                                if value_386 is None:
                                                                    raise PortableFault(1, None)
                                                                value_387 = value_386.get()
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = (value_387._fields[2].get() if value_387._addressed & (1 << 2) else value_387._fields[2])
                                                                value_389 = value_385 != value_388
                                                                value_374 = value_389
                                                            if value_374:
                                                                try:
                                                                    local_t2p_l9857_f3993768dc_328 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                            else:
                                                                pass
                                                value_351()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_390():
                                                    nonlocal local_t2p_l9854_202f1a9271_257, local_t2p_l9856_d5663f431d_289, local_t2p_l9857_f3993768dc_328, local_t2p_l9859_236d66f35f_338
                                                    try:
                                                        value_391 = local_t2p_l9859_236d66f35f_338
                                                        value_392 = value_391 + 1.0
                                                        local_t2p_l9859_236d66f35f_338 = value_392
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                value_390()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                                with _roots.heap.statement_context:
                                    value_393 = local_t2p_l9857_f3993768dc_328
                                    if value_393:
                                        def value_394():
                                            nonlocal local_t2p_l9854_202f1a9271_257, local_t2p_l9856_d5663f431d_289, local_t2p_l9857_f3993768dc_328
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_395 = local_t2p_l9854_202f1a9271_257
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_396 = _Vector([], 0)
                                                                    local_t2p_l9861_eed0a121bd_396 = _roots.bind(_Cell(value_396))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_398 = _roots.keep(local_t2p_l9861_eed0a121bd_396)
                                                                value_399 = value_398
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_400 = _Vector([], 0)
                                                                    local_t2p_l9862_476245a67e_400 = _roots.bind(_Cell(value_400))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_402 = _roots.keep(local_t2p_l9862_476245a67e_400)
                                                                value_403 = value_402
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_404 = _Vector([], 0)
                                                                    local_t2p_l9863_d130726aca_404 = _roots.bind(_Cell(value_404))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_406 = _roots.keep(local_t2p_l9863_d130726aca_404)
                                                                value_407 = value_406
                                                            value_408 = _roots.keep(unit_3aedb8bf3be5.Type_t2p_rt_css_selectors_ts_CssSelectorReads_7cf978a4b0(value_395, value_399, value_403, value_407))
                                                            local_t2p_l9864_f52ca5a726_408 = _roots.bind(_Cell(value_408))
                                                        value_410 = _roots.keep(local_t2p_l9864_f52ca5a726_408)
                                                        value_411 = value_410
                                                    local_t2p_l9865_c65c6cba69_411 = value_411
                                                    _roots.scopes[-1].append(local_t2p_l9865_c65c6cba69_411)
                                                try:
                                                    value_413 = local_t2p_l9854_202f1a9271_257
                                                    local_t2p_l9866_fec3aae54f_413 = value_413
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_415 = local_t2p_l9865_c65c6cba69_411
                                                    value_416 = _Cell(value_415)
                                                    _stmt_stack[-1].append(value_416)
                                                    value_417 = local_t2p_l9831_3f59564b2c_0.get()
                                                    _stmt_stack[-1].append(value_417)
                                                    value_418 = _Cell(value_417)
                                                    _stmt_stack[-1].append(value_418)
                                                    value_419 = local_t2p_l9837_fbdfccd634_6.get()
                                                    _stmt_stack[-1].append(value_419)
                                                    value_420 = _Cell(value_419)
                                                    _stmt_stack[-1].append(value_420)
                                                    value_421 = local_t2p_l9844_df3aafbe3d_109.get()
                                                    _stmt_stack[-1].append(value_421)
                                                    value_422 = _Cell(value_421)
                                                    _stmt_stack[-1].append(value_422)
                                                    value_423 = local_t2p_l9866_fec3aae54f_413
                                                    value_424 = _Cell(value_423)
                                                    _stmt_stack[-1].append(value_424)
                                                    def value_425(capture0, capture1, capture2, capture3):
                                                        def invoke():
                                                            return unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9(state, capture0, capture1, capture2, capture3)
                                                        def clone():
                                                            value_426 = capture0.get()
                                                            value_427 = _Cell(value_426)
                                                            value_428 = capture1.get()
                                                            value_429 = _Cell(value_428)
                                                            value_430 = capture2.get()
                                                            value_431 = _Cell(value_430)
                                                            value_432 = capture3.get()
                                                            value_433 = _Cell(value_432)
                                                            return value_425(value_427, value_429, value_431, value_433)
                                                        return _Function(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9, invoke, clone, state._function_code(unit_abede5e06c06.fn_t2p_rt_browser_style_ts_t2p_static_fn_53_61d5581ac9), (state, capture0, capture1, capture2, capture3,))
                                                    value_434 = _roots.keep(value_425(value_418, value_420, value_422, value_424))
                                                    value_435 = _Cell(value_434)
                                                    _stmt_stack[-1].append(value_435)
                                                    value_436 = unit_3aedb8bf3be5.fn_t2p_rt_css_selectors_ts_cssWithSelectorR_f0c7655d4e(state, value_416, value_435)
                                                try:
                                                    value_437 = None
                                                    try:
                                                        value_439 = local_t2p_l9838_b5b9f5ac86_7.get()
                                                        if value_439 is None:
                                                            raise PortableFault(1, None)
                                                        value_440 = value_439.get()
                                                        value_441 = local_t2p_l9854_202f1a9271_257
                                                        value_442 = value_441
                                                        if math.isnan(value_442):
                                                            value_442 = 0
                                                        elif math.isinf(value_442):
                                                            value_442 = ((1 << 64) - 1) if value_442 > 0 else 0
                                                        else:
                                                            value_442 = int(value_442)
                                                        value_443 = int(value_442) & ((1 << 64) - 1)
                                                        if value_443 < 0 or value_443 >= len(value_440.cells):
                                                            raise PortableFault(1, None)
                                                        value_444 = value_440.cells[value_443].get()
                                                        if value_444 is None:
                                                            raise PortableFault(1, None)
                                                        value_445 = value_444.get()
                                                        value_438 = value_445
                                                    except PortableFault as value_446:
                                                        value_437 = value_446
                                                        value_438 = None
                                                    value_447 = local_t2p_l9865_c65c6cba69_411
                                                    if value_447 is None:
                                                        raise PortableFault(1, None)
                                                    value_448 = value_447.get()
                                                    value_449 = (value_448._fields[1].get() if value_448._addressed & (1 << 1) else value_448._fields[1])
                                                    if value_437 is not None:
                                                        raise value_437
                                                    value_438._cell(2).value = value_449
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                        value_394()
                                    else:
                                        def value_450():
                                            nonlocal local_t2p_l9854_202f1a9271_257, local_t2p_l9856_d5663f431d_289, local_t2p_l9857_f3993768dc_328
                                            with _roots.heap.statement_context:
                                                value_451 = local_t2p_l9844_df3aafbe3d_109.get()
                                                _stmt_stack[-1].append(value_451)
                                                if value_451 is None:
                                                    raise PortableFault(1, None)
                                                value_452 = value_451.get()
                                                _stmt_stack[-1].append(value_452)
                                                value_453 = local_t2p_l9836_efc7701d6c_5.get()
                                                _stmt_stack[-1].append(value_453)
                                                if value_453 is None:
                                                    raise PortableFault(1, None)
                                                value_454 = value_453.get()
                                                _stmt_stack[-1].append(value_454)
                                                if value_454 is None:
                                                    raise PortableFault(1, None)
                                                value_455 = value_454.get()
                                                _stmt_stack[-1].append(value_455)
                                                value_456 = local_t2p_l9854_202f1a9271_257
                                                value_457 = value_456
                                                if math.isnan(value_457):
                                                    value_457 = 0
                                                elif math.isinf(value_457):
                                                    value_457 = ((1 << 64) - 1) if value_457 > 0 else 0
                                                else:
                                                    value_457 = int(value_457)
                                                value_458 = int(value_457) & ((1 << 64) - 1)
                                                if value_458 < 0 or value_458 >= len(value_455.cells):
                                                    raise PortableFault(1, None)
                                                value_459 = value_455.cells[value_458].get()
                                                _stmt_stack[-1].append(value_459)
                                                value_460 = value_452.capacity
                                                try:
                                                    value_452.cells.append(_Cell(value_459))
                                                    value_461 = len(value_452.cells)
                                                    value_452.capacity = value_460 if value_461 <= value_460 else max(value_461, max(1, value_460 * 2))
                                                    if value_452.capacity != value_460:
                                                        value_452.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_450()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_462 = local_t2p_l9854_202f1a9271_257
                                value_463 = value_462 + 1.0
                                local_t2p_l9854_202f1a9271_257 = value_463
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
                value_464 = local_t2p_l9832_cc9003eb95_1.get()
                value_465 = local_t2p_l9841_ce8901390e_41
                if value_464 is None:
                    raise PortableFault(1, None)
                value_464.value = value_465
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_466 = local_t2p_l9833_dd3cb19ec4_2.get()
                _stmt_stack[-1].append(value_466)
                value_467 = local_t2p_l9831_3f59564b2c_0.get()
                _stmt_stack[-1].append(value_467)
                if value_467 is None:
                    raise PortableFault(1, None)
                value_468 = value_467.get()
                _stmt_stack[-1].append(value_468)
                value_469 = (value_468._fields[4].get() if value_468._addressed & (1 << 4) else value_468._fields[4])
                if value_466 is None:
                    raise PortableFault(1, None)
                value_466.value = value_469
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
                value_470 = local_t2p_l9834_db2195470b_3.get()
                _stmt_stack[-1].append(value_470)
                value_471 = local_t2p_l9839_1832297d70_8.get()
                if value_470 is None:
                    raise PortableFault(1, None)
                value_470.value = value_471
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
                value_472 = local_t2p_l9836_efc7701d6c_5.get()
                value_473 = local_t2p_l9844_df3aafbe3d_109.get()
                if value_472 is None:
                    raise PortableFault(1, None)
                value_472.value = value_473
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_474 = local_t2p_l9835_ba3e21ac3a_4.get()
                _stmt_stack[-1].append(value_474)
                value_475 = local_t2p_l9831_3f59564b2c_0.get()
                _stmt_stack[-1].append(value_475)
                if value_475 is None:
                    raise PortableFault(1, None)
                value_476 = value_475.get()
                _stmt_stack[-1].append(value_476)
                value_477 = (value_476._fields[5].get() if value_476._addressed & (1 << 5) else value_476._fields[5])
                if value_474 is None:
                    raise PortableFault(1, None)
                value_474.value = value_477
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
                value_478 = local_t2p_l9844_df3aafbe3d_109.get()
                _roots.operands[0].append(value_478)
                return value_478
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
