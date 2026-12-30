# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_window_metadata_ts_Browse_074c52f6c9(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f77696e646f775f6d657461646174615f7473_s42726f7773657257696e646f7750726f70657274795f323634"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_symbol_b76a7ca153(self):
        return self._cell(1)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(2)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(3)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(4)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(5)

    @property
    def _slot_known_7117fff2d0(self):
        return self._cell(6)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(7)

    @property
    def _slot_getName_63178481c6(self):
        return self._cell(8)

    @property
    def _slot_getLength_33106425b6(self):
        return self._cell(9)

    @property
    def _slot_getText_93861f46c8(self):
        return self._cell(10)

    @property
    def _slot_setName_3e1a767c79(self):
        return self._cell(11)

    @property
    def _slot_setLength_b755645f3a(self):
        return self._cell(12)

    @property
    def _slot_setText_3e45066c16(self):
        return self._cell(13)

def fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, local_t2p_l0_f2d30b3280_0, local_t2p_l1_135d58562b_1, local_t2p_l2_2f5406a576_2, local_t2p_l3_4724bf89c3_3, local_t2p_l4_683efe3e44_4, local_t2p_l5_b0cb50bf84_5, local_t2p_l6_67104717c4_6, local_t2p_l7_cf2c831fd4_7, local_t2p_l8_73d7c64049_8, local_t2p_l9_48b1474cb7_9, local_t2p_l10_bfb1783f2d_10, local_t2p_l11_3de17e38ad_11, local_t2p_l12_ce5cecb714_12, local_t2p_l13_7c5e0b83ce_13, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
        local_t2p_l1_135d58562b_1 = local_t2p_l1_135d58562b_1._value if not local_t2p_l1_135d58562b_1._state else local_t2p_l1_135d58562b_1.get()
        local_t2p_l2_2f5406a576_2 = local_t2p_l2_2f5406a576_2._value if not local_t2p_l2_2f5406a576_2._state else local_t2p_l2_2f5406a576_2.get()
        local_t2p_l3_4724bf89c3_3 = local_t2p_l3_4724bf89c3_3._value if not local_t2p_l3_4724bf89c3_3._state else local_t2p_l3_4724bf89c3_3.get()
        local_t2p_l4_683efe3e44_4 = local_t2p_l4_683efe3e44_4._value if not local_t2p_l4_683efe3e44_4._state else local_t2p_l4_683efe3e44_4.get()
        local_t2p_l5_b0cb50bf84_5 = local_t2p_l5_b0cb50bf84_5._value if not local_t2p_l5_b0cb50bf84_5._state else local_t2p_l5_b0cb50bf84_5.get()
        local_t2p_l6_67104717c4_6 = local_t2p_l6_67104717c4_6._value if not local_t2p_l6_67104717c4_6._state else local_t2p_l6_67104717c4_6.get()
        local_t2p_l7_cf2c831fd4_7 = local_t2p_l7_cf2c831fd4_7._value if not local_t2p_l7_cf2c831fd4_7._state else local_t2p_l7_cf2c831fd4_7.get()
        local_t2p_l8_73d7c64049_8 = local_t2p_l8_73d7c64049_8._value if not local_t2p_l8_73d7c64049_8._state else local_t2p_l8_73d7c64049_8.get()
        local_t2p_l9_48b1474cb7_9 = local_t2p_l9_48b1474cb7_9._value if not local_t2p_l9_48b1474cb7_9._state else local_t2p_l9_48b1474cb7_9.get()
        local_t2p_l10_bfb1783f2d_10 = local_t2p_l10_bfb1783f2d_10._value if not local_t2p_l10_bfb1783f2d_10._state else local_t2p_l10_bfb1783f2d_10.get()
        local_t2p_l11_3de17e38ad_11 = local_t2p_l11_3de17e38ad_11._value if not local_t2p_l11_3de17e38ad_11._state else local_t2p_l11_3de17e38ad_11.get()
        local_t2p_l12_ce5cecb714_12 = local_t2p_l12_ce5cecb714_12._value if not local_t2p_l12_ce5cecb714_12._state else local_t2p_l12_ce5cecb714_12.get()
        local_t2p_l13_7c5e0b83ce_13 = local_t2p_l13_7c5e0b83ce_13._value if not local_t2p_l13_7c5e0b83ce_13._state else local_t2p_l13_7c5e0b83ce_13.get()
    try:
        value_15 = local_t2p_l0_f2d30b3280_0
        value_16 = local_t2p_l1_135d58562b_1
        value_17 = local_t2p_l2_2f5406a576_2
        value_18 = local_t2p_l3_4724bf89c3_3
        value_19 = local_t2p_l4_683efe3e44_4
        value_20 = local_t2p_l5_b0cb50bf84_5
        value_21 = local_t2p_l6_67104717c4_6
        value_22 = local_t2p_l7_cf2c831fd4_7
        value_23 = local_t2p_l8_73d7c64049_8
        value_24 = local_t2p_l9_48b1474cb7_9
        value_25 = local_t2p_l10_bfb1783f2d_10
        value_26 = local_t2p_l11_3de17e38ad_11
        value_27 = local_t2p_l12_ce5cecb714_12
        value_28 = local_t2p_l13_7c5e0b83ce_13
        value_29 = Type_t2p_rt_browser_window_metadata_ts_Browse_074c52f6c9(value_15, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_23, value_24, value_25, value_26, value_27, value_28)
        local_t2p_l14_1e0578a88a_29 = _Cell(value_29)
        value_31 = local_t2p_l14_1e0578a88a_29
        value_32 = value_31
        return value_32
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084 = False
def fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084(state, local_t2p_l15_c11a0aeb31_0, _by_value=False):
    "Generated function: fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
    global _linked_fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084, unit_c5fed1039dd5, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_browser_window_metadata_ts_browse_89da43f084 = True
    try:
        value_2 = local_t2p_l15_c11a0aeb31_0
        value_3 = value_2 == "Window.global"
        if value_3:
            value_4 = []
            for value_5 in (
                ("Object", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Function", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Number", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("parseFloat", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("parseInt", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
            ):
                value_6 = _Cell(value_5[0])
                value_7 = _Cell(value_5[1])
                value_8 = _Cell(value_5[2])
                value_9 = _Cell(value_5[3])
                value_10 = _Cell(value_5[4])
                value_11 = _Cell(value_5[5])
                value_12 = _Cell(value_5[6])
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_14 = _Cell(value_13)
                value_15 = _Cell(value_5[7])
                value_16 = _Cell(value_5[8])
                value_17 = _Cell(value_5[9])
                value_18 = _Cell(value_5[10])
                value_19 = _Cell(value_5[11])
                value_20 = _Cell(value_5[12])
                value_21 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, value_6, value_7, value_8, value_9, value_10, value_11, value_12, value_14, value_15, value_16, value_17, value_18, value_19, value_20)
                value_22 = _Cell(value_21)
                value_4.append(value_22)
            if 0.0 == 0.0:
                value_23 = float('nan') if 1.0 == 0.0 or math.isnan(1.0) else math.copysign(float('inf'), 1.0 * math.copysign(1.0, 0.0))
            else:
                value_23 = 1.0 / 0.0
            value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_23, True)
            value_25 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "Infinity", False, False, False, False, False, True, value_24, "", 0.0, "", "", 0.0, "", True)
            value_26 = _Cell(value_25)
            value_4.append(value_26)
            if 0.0 == 0.0:
                value_27 = float('nan') if 0.0 == 0.0 or math.isnan(0.0) else math.copysign(float('inf'), 0.0 * math.copysign(1.0, 0.0))
            else:
                value_27 = 0.0 / 0.0
            value_28 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, value_27, True)
            value_29 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "NaN", False, False, False, False, False, True, value_28, "", 0.0, "", "", 0.0, "", True)
            value_30 = _Cell(value_29)
            value_4.append(value_30)
            for value_31 in (
                ("undefined", False, False, False, False, False, True, "", 0.0, "", "", 0.0, "",),
                ("Boolean", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("String", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Symbol", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Date", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Promise", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RegExp", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Error", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AggregateError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EvalError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RangeError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReferenceError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SyntaxError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TypeError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("URIError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("globalThis", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("JSON", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Math", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Intl", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ArrayBuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Atomics", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Uint8Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Int8Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Uint16Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Int16Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Uint32Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Int32Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BigUint64Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BigInt64Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Uint8ClampedArray", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Float32Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Float64Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DataView", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Map", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BigInt", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Set", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Iterator", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WeakMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WeakSet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Proxy", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Reflect", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FinalizationRegistry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WeakRef", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("decodeURI", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("decodeURIComponent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("encodeURI", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("encodeURIComponent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("escape", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("unescape", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("eval", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("isFinite", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("isNaN", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("console", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Option", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Image", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Audio", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitURL", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitRTCPeerConnection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitMediaStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebKitMutationObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebKitCSSMatrix", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FeaturePolicy", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XPathResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XPathExpression", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XPathEvaluator", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XMLSerializer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XMLHttpRequestUpload", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XMLHttpRequestEventTarget", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XMLHttpRequest", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XMLDocument", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WritableStreamDefaultWriter", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WritableStreamDefaultController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WritableStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Worker", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WindowControlsOverlayGeometryChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WindowControlsOverlay", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Window", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WheelEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebSocket", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLVertexArrayObject", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLUniformLocation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLTransformFeedback", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLTexture", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLSync", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLShaderPrecisionFormat", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLShader", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLSampler", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLRenderingContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLRenderbuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLQuery", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLProgram", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLObject", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLFramebuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLContextEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLBuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGLActiveInfo", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebGL2RenderingContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WaveShaperNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VisualViewport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VisibilityStateEntry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VirtualKeyboardGeometryChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ViewTransitionTypeSet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ViewTransition", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ViewTimeline", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VideoPlaybackQuality", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VideoFrame", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VideoColorSpace", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ValidityState", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VTTCue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("UserActivation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("URLSearchParams", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("URLPattern", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("URL", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("UIEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TrustedTypePolicyFactory", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TrustedTypePolicy", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TrustedScriptURL", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TrustedScript", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TrustedHTML", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TreeWalker", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TransitionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TransformStreamDefaultController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TransformStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TrackEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TouchList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TouchEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Touch", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ToggleEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TimeRanges", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextUpdateEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextTrackList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextTrackCueList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextTrackCue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextTrack", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextMetrics", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextFormatUpdateEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextFormat", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextEncoderStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextEncoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextDecoderStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TextDecoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Text", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TaskSignal", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TaskPriorityChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TaskController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TaskAttributionTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SyncManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Subscriber", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SubmitEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StyleSheetList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StyleSheet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StylePropertyMapReadOnly", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StylePropertyMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StorageEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Storage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StereoPannerNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StaticRange", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SourceBufferList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SourceBuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ShadowRoot", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Selection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SecurityPolicyViolationEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ScrollTimeline", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ScriptProcessorNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ScreenOrientation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Screen", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Scheduling", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Scheduler", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGViewElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGUseElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGUnitTypes", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTransformList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTransform", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTitleElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTextPositioningElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTextPathElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTextElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTextContentElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGTSpanElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGSymbolElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGSwitchElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGStyleElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGStringList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGStopElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGSetElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGScriptElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGSVGElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGRectElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGRect", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGRadialGradientElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGPreserveAspectRatio", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGPolylineElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGPolygonElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGPointList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGPoint", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGPatternElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGPathElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGNumberList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGNumber", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGMetadataElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGMatrix", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGMaskElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGMarkerElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGMPathElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGLinearGradientElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGLineElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGLengthList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGLength", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGImageElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGGraphicsElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGGradientElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGGeometryElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGGElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGForeignObjectElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFilterElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFETurbulenceElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFETileElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFESpotLightElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFESpecularLightingElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEPointLightElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEOffsetElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEMorphologyElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEMergeNodeElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEMergeElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEImageElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEGaussianBlurElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEFuncRElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEFuncGElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEFuncBElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEFuncAElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEFloodElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEDropShadowElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEDistantLightElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEDisplacementMapElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEDiffuseLightingElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEConvolveMatrixElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFECompositeElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEComponentTransferElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEColorMatrixElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGFEBlendElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGEllipseElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGDescElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGDefsElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGComponentTransferFunctionElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGClipPathElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGCircleElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimationElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedTransformList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedString", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedRect", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedPreserveAspectRatio", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedNumberList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedNumber", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedLengthList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedLength", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedInteger", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedEnumeration", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedBoolean", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimatedAngle", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimateTransformElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimateMotionElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAnimateElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAngle", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SVGAElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Response", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ResizeObserverSize", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ResizeObserverEntry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ResizeObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Request", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReportingObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReportBody", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReadableStreamDefaultReader", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReadableStreamDefaultController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReadableStreamBYOBRequest", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReadableStreamBYOBReader", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReadableStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ReadableByteStreamController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Range", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RadioNodeList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCTrackEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCStatsReport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCSessionDescription", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCSctpTransport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCRtpTransceiver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCRtpSender", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCRtpReceiver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCPeerConnectionIceEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCPeerConnectionIceErrorEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCPeerConnection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCIceTransport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCIceCandidate", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCErrorEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCEncodedVideoFrame", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCEncodedAudioFrame", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCDtlsTransport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCDataChannelEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCDTMFToneChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCDTMFSender", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCCertificate", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PromiseRejectionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ProgressEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ProcessingInstruction", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PopStateEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PointerEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PluginArray", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Plugin", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PictureInPictureWindow", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PictureInPictureEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PermissionsPolicy", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Permissions", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PermissionStatus", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PeriodicWave", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceTimingConfidence", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceServerTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceResourceTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformancePaintTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceObserverEntryList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceNavigationTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceNavigation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceMeasure", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceMark", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceLongTaskTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceEventTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceEntry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceElementTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Performance", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Path2D", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PannerNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PageTransitionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PageRevealEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OverconstrainedError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OscillatorNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OffscreenCanvasRenderingContext2D", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OffscreenCanvas", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OfflineAudioContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OfflineAudioCompletionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Observable", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NodeList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NodeIterator", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NodeFilter", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Node", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NetworkInformation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigatorUAData", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Navigator", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigationTransition", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigationPrecommitController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigationHistoryEntry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigationDestination", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigationCurrentEntryChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigationActivation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Navigation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigateEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NamedNodeMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MutationRecord", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MutationObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MouseEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MimeTypeArray", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MimeType", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MessagePort", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MessageEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MessageChannel", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamTrackVideoStats", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamTrackProcessor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamTrackGenerator", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamTrackEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamTrackAudioStats", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamTrack", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamAudioSourceNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStreamAudioDestinationNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaSourceHandle", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaSource", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaRecorder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaQueryListEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaQueryList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaEncryptedEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaElementAudioSourceNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaCapabilities", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MathMLElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Location", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LayoutShiftAttribution", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LayoutShift", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LargestContentfulPaint", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("KeyframeEffect", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("KeyboardEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IntersectionObserverEntry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IntersectionObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("InterestEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("InputEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("InputDeviceInfo", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("InputDeviceCapabilities", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Ink", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ImageData", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ImageBitmapRenderingContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ImageBitmap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IdleDeadline", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IIRFilterNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBVersionChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBTransaction", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBRequest", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBRecord", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBOpenDBRequest", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBObjectStore", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBKeyRange", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBIndex", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBFactory", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBDatabase", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBCursorWithValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IDBCursor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("History", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HighlightRegistry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Highlight", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Headers", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HashChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLVideoElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLUnknownElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLUListElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTrackElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTitleElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTimeElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTextAreaElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTemplateElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTableSectionElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTableRowElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTableElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTableColElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTableCellElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLTableCaptionElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLStyleElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLSpanElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLSourceElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLSlotElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLSelectedContentElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLSelectElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLScriptElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLQuoteElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLProgressElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLPreElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLPictureElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLParamElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLParagraphElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLOutputElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLOptionsCollection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLOptionElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLOptGroupElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLObjectElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLOListElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLModElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLMeterElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLMetaElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLMenuElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLMediaElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLMarqueeElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLMapElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLLinkElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLLegendElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLLabelElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLLIElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLInputElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLImageElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLIFrameElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLHtmlElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLHeadingElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLHeadElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLHRElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLFrameSetElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLFrameElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLFormElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLFormControlsCollection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLFontElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLFieldSetElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLEmbedElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDocument", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDivElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDirectoryElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDialogElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDetailsElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDataListElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDataElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLDListElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLCollection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLCanvasElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLButtonElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLBodyElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLBaseElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLBRElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLAudioElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLAreaElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLAnchorElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLAllCollection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GeolocationPositionError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GeolocationPosition", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GeolocationCoordinates", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Geolocation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GamepadHapticActuator", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GamepadEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GamepadButton", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Gamepad", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GainNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FormDataEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FormData", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FontFaceSetLoadEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FontFaceSet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FontFace", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FocusEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FileReader", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FileList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("File", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("External", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EventTarget", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EventSource", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EventCounts", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Event", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ErrorEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EncodedVideoChunk", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EncodedAudioChunk", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ElementInternals", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Element", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EditContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DynamicsCompressorNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DragEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DocumentType", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DocumentTimeline", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DocumentFragment", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Document", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DelegatedInkTrailPresenter", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DelayNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DecompressionStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DataTransferItemList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DataTransferItem", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DataTransfer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMTokenList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMStringMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMStringList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMRectReadOnly", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMRectList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMRect", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMQuad", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMPointReadOnly", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMPoint", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMParser", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMMatrixReadOnly", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMMatrix", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMImplementation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMException", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DOMError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CustomStateSet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CustomEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CustomElementRegistry", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Crypto", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CountQueuingStrategy", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ConvolverNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ContentVisibilityAutoStateChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ConstantSourceNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CompressionStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CompositionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Comment", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CommandEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CloseWatcher", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CloseEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ClipboardEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CharacterData", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CharacterBoundsUpdateEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ChannelSplitterNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ChannelMergerNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CaretPosition", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CanvasRenderingContext2D", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CanvasPattern", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CanvasGradient", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CanvasCaptureMediaStreamTrack", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSViewTransitionRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSVariableReferenceValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSUnparsedValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSUnitValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSTranslate", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSTransition", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSTransformValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSTransformComponent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSSupportsRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSStyleValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSStyleSheet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSStyleRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSStyleDeclaration", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSStartingStyleRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSSkewY", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSSkewX", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSSkew", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSScopeRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSScale", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSRuleList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSRotate", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSPropertyRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSPositionValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSPositionTryRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSPositionTryDescriptors", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSPerspective", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSPageRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSNumericValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSNumericArray", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSNestedDeclarations", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSNamespaceRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMediaRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMatrixComponent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathSum", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathProduct", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathNegate", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathMin", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathMax", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathInvert", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMathClamp", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSMarginRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSLayerStatementRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSLayerBlockRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSKeywordValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSKeyframesRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSKeyframeRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSImportRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSImageValue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSGroupingRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSFontPaletteValuesRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSFontFaceRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSCounterStyleRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSContainerRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSConditionRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSAnimation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSS", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSPViolationReportBody", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CDATASection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ByteLengthQueuingStrategy", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BrowserCaptureMediaStreamTrack", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BroadcastChannel", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BlobEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Blob", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BiquadFilterNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BeforeUnloadEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BeforeInstallPromptEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BaseAudioContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BarProp", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioWorkletNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioSinkInfo", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioScheduledSourceNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioProcessingEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioParamMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioParam", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioListener", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioDestinationNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioData", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioBufferSourceNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioBuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Attr", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AnimationTimeline", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AnimationPlaybackEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AnimationEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AnimationEffect", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Animation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AnalyserNode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AbstractRange", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AbortSignal", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AbortController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("window", False, True, False, False, True, False, "get window", 0.0, "function get window() { [native code] }", "", 0.0, "",),
                ("self", False, True, False, True, True, False, "get self", 0.0, "function get self() { [native code] }", "set self", 1.0, "function set self() { [native code] }",),
                ("document", False, True, False, False, True, False, "get document", 0.0, "function get document() { [native code] }", "", 0.0, "",),
                ("name", False, True, False, True, True, False, "get name", 0.0, "function get name() { [native code] }", "set name", 1.0, "function set name() { [native code] }",),
                ("location", False, True, False, False, True, False, "get location", 0.0, "function get location() { [native code] }", "set location", 1.0, "function set location() { [native code] }",),
                ("customElements", False, True, False, True, True, False, "get customElements", 0.0, "function get customElements() { [native code] }", "", 0.0, "",),
                ("history", False, True, False, True, True, False, "get history", 0.0, "function get history() { [native code] }", "", 0.0, "",),
                ("navigation", False, True, False, True, True, False, "get navigation", 0.0, "function get navigation() { [native code] }", "set navigation", 1.0, "function set navigation() { [native code] }",),
                ("locationbar", False, True, False, True, True, False, "get locationbar", 0.0, "function get locationbar() { [native code] }", "set locationbar", 1.0, "function set locationbar() { [native code] }",),
                ("menubar", False, True, False, True, True, False, "get menubar", 0.0, "function get menubar() { [native code] }", "set menubar", 1.0, "function set menubar() { [native code] }",),
                ("personalbar", False, True, False, True, True, False, "get personalbar", 0.0, "function get personalbar() { [native code] }", "set personalbar", 1.0, "function set personalbar() { [native code] }",),
                ("scrollbars", False, True, False, True, True, False, "get scrollbars", 0.0, "function get scrollbars() { [native code] }", "set scrollbars", 1.0, "function set scrollbars() { [native code] }",),
                ("statusbar", False, True, False, True, True, False, "get statusbar", 0.0, "function get statusbar() { [native code] }", "set statusbar", 1.0, "function set statusbar() { [native code] }",),
                ("toolbar", False, True, False, True, True, False, "get toolbar", 0.0, "function get toolbar() { [native code] }", "set toolbar", 1.0, "function set toolbar() { [native code] }",),
                ("status", False, True, False, True, True, False, "get status", 0.0, "function get status() { [native code] }", "set status", 1.0, "function set status() { [native code] }",),
                ("closed", False, True, False, True, True, False, "get closed", 0.0, "function get closed() { [native code] }", "", 0.0, "",),
                ("frames", False, True, False, True, True, False, "get frames", 0.0, "function get frames() { [native code] }", "set frames", 1.0, "function set frames() { [native code] }",),
                ("length", False, True, False, True, True, False, "get length", 0.0, "function get length() { [native code] }", "set length", 1.0, "function set length() { [native code] }",),
                ("top", False, True, False, False, True, False, "get top", 0.0, "function get top() { [native code] }", "", 0.0, "",),
                ("opener", False, True, False, True, True, False, "get opener", 0.0, "function get opener() { [native code] }", "set opener", 1.0, "function set opener() { [native code] }",),
                ("parent", False, True, False, True, True, False, "get parent", 0.0, "function get parent() { [native code] }", "set parent", 1.0, "function set parent() { [native code] }",),
                ("frameElement", False, True, False, True, True, False, "get frameElement", 0.0, "function get frameElement() { [native code] }", "", 0.0, "",),
                ("navigator", False, True, False, True, True, False, "get navigator", 0.0, "function get navigator() { [native code] }", "", 0.0, "",),
                ("origin", False, True, False, True, True, False, "get origin", 0.0, "function get origin() { [native code] }", "set origin", 1.0, "function set origin() { [native code] }",),
                ("external", False, True, False, True, True, False, "get external", 0.0, "function get external() { [native code] }", "set external", 1.0, "function set external() { [native code] }",),
                ("screen", False, True, False, True, True, False, "get screen", 0.0, "function get screen() { [native code] }", "set screen", 1.0, "function set screen() { [native code] }",),
                ("innerWidth", False, True, False, True, True, False, "get innerWidth", 0.0, "function get innerWidth() { [native code] }", "set innerWidth", 1.0, "function set innerWidth() { [native code] }",),
                ("innerHeight", False, True, False, True, True, False, "get innerHeight", 0.0, "function get innerHeight() { [native code] }", "set innerHeight", 1.0, "function set innerHeight() { [native code] }",),
                ("scrollX", False, True, False, True, True, False, "get scrollX", 0.0, "function get scrollX() { [native code] }", "set scrollX", 1.0, "function set scrollX() { [native code] }",),
                ("pageXOffset", False, True, False, True, True, False, "get pageXOffset", 0.0, "function get pageXOffset() { [native code] }", "set pageXOffset", 1.0, "function set pageXOffset() { [native code] }",),
                ("scrollY", False, True, False, True, True, False, "get scrollY", 0.0, "function get scrollY() { [native code] }", "set scrollY", 1.0, "function set scrollY() { [native code] }",),
                ("pageYOffset", False, True, False, True, True, False, "get pageYOffset", 0.0, "function get pageYOffset() { [native code] }", "set pageYOffset", 1.0, "function set pageYOffset() { [native code] }",),
                ("visualViewport", False, True, False, True, True, False, "get visualViewport", 0.0, "function get visualViewport() { [native code] }", "set visualViewport", 1.0, "function set visualViewport() { [native code] }",),
                ("screenX", False, True, False, True, True, False, "get screenX", 0.0, "function get screenX() { [native code] }", "set screenX", 1.0, "function set screenX() { [native code] }",),
                ("screenY", False, True, False, True, True, False, "get screenY", 0.0, "function get screenY() { [native code] }", "set screenY", 1.0, "function set screenY() { [native code] }",),
                ("outerWidth", False, True, False, True, True, False, "get outerWidth", 0.0, "function get outerWidth() { [native code] }", "set outerWidth", 1.0, "function set outerWidth() { [native code] }",),
                ("outerHeight", False, True, False, True, True, False, "get outerHeight", 0.0, "function get outerHeight() { [native code] }", "set outerHeight", 1.0, "function set outerHeight() { [native code] }",),
                ("devicePixelRatio", False, True, False, True, True, False, "get devicePixelRatio", 0.0, "function get devicePixelRatio() { [native code] }", "set devicePixelRatio", 1.0, "function set devicePixelRatio() { [native code] }",),
                ("onpagereveal", False, True, False, True, True, False, "get onpagereveal", 0.0, "function get onpagereveal() { [native code] }", "set onpagereveal", 1.0, "function set onpagereveal() { [native code] }",),
                ("event", False, True, False, True, True, False, "get event", 0.0, "function get event() { [native code] }", "set event", 1.0, "function set event() { [native code] }",),
                ("clientInformation", False, True, False, True, True, False, "get clientInformation", 0.0, "function get clientInformation() { [native code] }", "set clientInformation", 1.0, "function set clientInformation() { [native code] }",),
                ("offscreenBuffering", False, False, False, True, True, False, "get offscreenBuffering", 0.0, "function get offscreenBuffering() { [native code] }", "set offscreenBuffering", 1.0, "function set offscreenBuffering() { [native code] }",),
                ("screenLeft", False, True, False, True, True, False, "get screenLeft", 0.0, "function get screenLeft() { [native code] }", "set screenLeft", 1.0, "function set screenLeft() { [native code] }",),
                ("screenTop", False, True, False, True, True, False, "get screenTop", 0.0, "function get screenTop() { [native code] }", "set screenTop", 1.0, "function set screenTop() { [native code] }",),
                ("styleMedia", False, True, False, True, True, False, "get styleMedia", 0.0, "function get styleMedia() { [native code] }", "", 0.0, "",),
                ("onsearch", False, True, False, True, True, False, "get onsearch", 0.0, "function get onsearch() { [native code] }", "set onsearch", 1.0, "function set onsearch() { [native code] }",),
                ("onappinstalled", False, True, False, True, True, False, "get onappinstalled", 0.0, "function get onappinstalled() { [native code] }", "set onappinstalled", 1.0, "function set onappinstalled() { [native code] }",),
                ("onbeforeinstallprompt", False, True, False, True, True, False, "get onbeforeinstallprompt", 0.0, "function get onbeforeinstallprompt() { [native code] }", "set onbeforeinstallprompt", 1.0, "function set onbeforeinstallprompt() { [native code] }",),
                ("onabort", False, True, False, True, True, False, "get onabort", 0.0, "function get onabort() { [native code] }", "set onabort", 1.0, "function set onabort() { [native code] }",),
                ("onbeforeinput", False, True, False, True, True, False, "get onbeforeinput", 0.0, "function get onbeforeinput() { [native code] }", "set onbeforeinput", 1.0, "function set onbeforeinput() { [native code] }",),
                ("onbeforematch", False, True, False, True, True, False, "get onbeforematch", 0.0, "function get onbeforematch() { [native code] }", "set onbeforematch", 1.0, "function set onbeforematch() { [native code] }",),
                ("onbeforetoggle", False, True, False, True, True, False, "get onbeforetoggle", 0.0, "function get onbeforetoggle() { [native code] }", "set onbeforetoggle", 1.0, "function set onbeforetoggle() { [native code] }",),
                ("onblur", False, True, False, True, True, False, "get onblur", 0.0, "function get onblur() { [native code] }", "set onblur", 1.0, "function set onblur() { [native code] }",),
                ("oncancel", False, True, False, True, True, False, "get oncancel", 0.0, "function get oncancel() { [native code] }", "set oncancel", 1.0, "function set oncancel() { [native code] }",),
                ("oncanplay", False, True, False, True, True, False, "get oncanplay", 0.0, "function get oncanplay() { [native code] }", "set oncanplay", 1.0, "function set oncanplay() { [native code] }",),
                ("oncanplaythrough", False, True, False, True, True, False, "get oncanplaythrough", 0.0, "function get oncanplaythrough() { [native code] }", "set oncanplaythrough", 1.0, "function set oncanplaythrough() { [native code] }",),
                ("onchange", False, True, False, True, True, False, "get onchange", 0.0, "function get onchange() { [native code] }", "set onchange", 1.0, "function set onchange() { [native code] }",),
                ("onclick", False, True, False, True, True, False, "get onclick", 0.0, "function get onclick() { [native code] }", "set onclick", 1.0, "function set onclick() { [native code] }",),
                ("onclose", False, True, False, True, True, False, "get onclose", 0.0, "function get onclose() { [native code] }", "set onclose", 1.0, "function set onclose() { [native code] }",),
                ("oncommand", False, True, False, True, True, False, "get oncommand", 0.0, "function get oncommand() { [native code] }", "set oncommand", 1.0, "function set oncommand() { [native code] }",),
                ("oncontentvisibilityautostatechange", False, True, False, True, True, False, "get oncontentvisibilityautostatechange", 0.0, "function get oncontentvisibilityautostatechange() { [native code] }", "set oncontentvisibilityautostatechange", 1.0, "function set oncontentvisibilityautostatechange() { [native code] }",),
                ("oncontextlost", False, True, False, True, True, False, "get oncontextlost", 0.0, "function get oncontextlost() { [native code] }", "set oncontextlost", 1.0, "function set oncontextlost() { [native code] }",),
                ("oncontextmenu", False, True, False, True, True, False, "get oncontextmenu", 0.0, "function get oncontextmenu() { [native code] }", "set oncontextmenu", 1.0, "function set oncontextmenu() { [native code] }",),
                ("oncontextrestored", False, True, False, True, True, False, "get oncontextrestored", 0.0, "function get oncontextrestored() { [native code] }", "set oncontextrestored", 1.0, "function set oncontextrestored() { [native code] }",),
                ("oncuechange", False, True, False, True, True, False, "get oncuechange", 0.0, "function get oncuechange() { [native code] }", "set oncuechange", 1.0, "function set oncuechange() { [native code] }",),
                ("ondblclick", False, True, False, True, True, False, "get ondblclick", 0.0, "function get ondblclick() { [native code] }", "set ondblclick", 1.0, "function set ondblclick() { [native code] }",),
                ("ondrag", False, True, False, True, True, False, "get ondrag", 0.0, "function get ondrag() { [native code] }", "set ondrag", 1.0, "function set ondrag() { [native code] }",),
                ("ondragend", False, True, False, True, True, False, "get ondragend", 0.0, "function get ondragend() { [native code] }", "set ondragend", 1.0, "function set ondragend() { [native code] }",),
                ("ondragenter", False, True, False, True, True, False, "get ondragenter", 0.0, "function get ondragenter() { [native code] }", "set ondragenter", 1.0, "function set ondragenter() { [native code] }",),
                ("ondragleave", False, True, False, True, True, False, "get ondragleave", 0.0, "function get ondragleave() { [native code] }", "set ondragleave", 1.0, "function set ondragleave() { [native code] }",),
                ("ondragover", False, True, False, True, True, False, "get ondragover", 0.0, "function get ondragover() { [native code] }", "set ondragover", 1.0, "function set ondragover() { [native code] }",),
                ("ondragstart", False, True, False, True, True, False, "get ondragstart", 0.0, "function get ondragstart() { [native code] }", "set ondragstart", 1.0, "function set ondragstart() { [native code] }",),
                ("ondrop", False, True, False, True, True, False, "get ondrop", 0.0, "function get ondrop() { [native code] }", "set ondrop", 1.0, "function set ondrop() { [native code] }",),
                ("ondurationchange", False, True, False, True, True, False, "get ondurationchange", 0.0, "function get ondurationchange() { [native code] }", "set ondurationchange", 1.0, "function set ondurationchange() { [native code] }",),
                ("onemptied", False, True, False, True, True, False, "get onemptied", 0.0, "function get onemptied() { [native code] }", "set onemptied", 1.0, "function set onemptied() { [native code] }",),
                ("onended", False, True, False, True, True, False, "get onended", 0.0, "function get onended() { [native code] }", "set onended", 1.0, "function set onended() { [native code] }",),
                ("onerror", False, True, False, True, True, False, "get onerror", 0.0, "function get onerror() { [native code] }", "set onerror", 1.0, "function set onerror() { [native code] }",),
                ("onfocus", False, True, False, True, True, False, "get onfocus", 0.0, "function get onfocus() { [native code] }", "set onfocus", 1.0, "function set onfocus() { [native code] }",),
                ("onformdata", False, True, False, True, True, False, "get onformdata", 0.0, "function get onformdata() { [native code] }", "set onformdata", 1.0, "function set onformdata() { [native code] }",),
                ("oninput", False, True, False, True, True, False, "get oninput", 0.0, "function get oninput() { [native code] }", "set oninput", 1.0, "function set oninput() { [native code] }",),
                ("oninvalid", False, True, False, True, True, False, "get oninvalid", 0.0, "function get oninvalid() { [native code] }", "set oninvalid", 1.0, "function set oninvalid() { [native code] }",),
                ("onkeydown", False, True, False, True, True, False, "get onkeydown", 0.0, "function get onkeydown() { [native code] }", "set onkeydown", 1.0, "function set onkeydown() { [native code] }",),
                ("onkeypress", False, True, False, True, True, False, "get onkeypress", 0.0, "function get onkeypress() { [native code] }", "set onkeypress", 1.0, "function set onkeypress() { [native code] }",),
                ("onkeyup", False, True, False, True, True, False, "get onkeyup", 0.0, "function get onkeyup() { [native code] }", "set onkeyup", 1.0, "function set onkeyup() { [native code] }",),
                ("onload", False, True, False, True, True, False, "get onload", 0.0, "function get onload() { [native code] }", "set onload", 1.0, "function set onload() { [native code] }",),
                ("onloadeddata", False, True, False, True, True, False, "get onloadeddata", 0.0, "function get onloadeddata() { [native code] }", "set onloadeddata", 1.0, "function set onloadeddata() { [native code] }",),
                ("onloadedmetadata", False, True, False, True, True, False, "get onloadedmetadata", 0.0, "function get onloadedmetadata() { [native code] }", "set onloadedmetadata", 1.0, "function set onloadedmetadata() { [native code] }",),
                ("onloadstart", False, True, False, True, True, False, "get onloadstart", 0.0, "function get onloadstart() { [native code] }", "set onloadstart", 1.0, "function set onloadstart() { [native code] }",),
                ("onmousedown", False, True, False, True, True, False, "get onmousedown", 0.0, "function get onmousedown() { [native code] }", "set onmousedown", 1.0, "function set onmousedown() { [native code] }",),
                ("onmouseenter", False, True, False, True, True, False, "get onmouseenter", 0.0, "function get onmouseenter() { [native code] }", "set onmouseenter", 1.0, "function set onmouseenter() { [native code] }",),
                ("onmouseleave", False, True, False, True, True, False, "get onmouseleave", 0.0, "function get onmouseleave() { [native code] }", "set onmouseleave", 1.0, "function set onmouseleave() { [native code] }",),
                ("onmousemove", False, True, False, True, True, False, "get onmousemove", 0.0, "function get onmousemove() { [native code] }", "set onmousemove", 1.0, "function set onmousemove() { [native code] }",),
                ("onmouseout", False, True, False, True, True, False, "get onmouseout", 0.0, "function get onmouseout() { [native code] }", "set onmouseout", 1.0, "function set onmouseout() { [native code] }",),
                ("onmouseover", False, True, False, True, True, False, "get onmouseover", 0.0, "function get onmouseover() { [native code] }", "set onmouseover", 1.0, "function set onmouseover() { [native code] }",),
                ("onmouseup", False, True, False, True, True, False, "get onmouseup", 0.0, "function get onmouseup() { [native code] }", "set onmouseup", 1.0, "function set onmouseup() { [native code] }",),
                ("onmousewheel", False, True, False, True, True, False, "get onmousewheel", 0.0, "function get onmousewheel() { [native code] }", "set onmousewheel", 1.0, "function set onmousewheel() { [native code] }",),
                ("onpause", False, True, False, True, True, False, "get onpause", 0.0, "function get onpause() { [native code] }", "set onpause", 1.0, "function set onpause() { [native code] }",),
                ("onplay", False, True, False, True, True, False, "get onplay", 0.0, "function get onplay() { [native code] }", "set onplay", 1.0, "function set onplay() { [native code] }",),
                ("onplaying", False, True, False, True, True, False, "get onplaying", 0.0, "function get onplaying() { [native code] }", "set onplaying", 1.0, "function set onplaying() { [native code] }",),
                ("onprogress", False, True, False, True, True, False, "get onprogress", 0.0, "function get onprogress() { [native code] }", "set onprogress", 1.0, "function set onprogress() { [native code] }",),
                ("onratechange", False, True, False, True, True, False, "get onratechange", 0.0, "function get onratechange() { [native code] }", "set onratechange", 1.0, "function set onratechange() { [native code] }",),
                ("onreset", False, True, False, True, True, False, "get onreset", 0.0, "function get onreset() { [native code] }", "set onreset", 1.0, "function set onreset() { [native code] }",),
                ("onresize", False, True, False, True, True, False, "get onresize", 0.0, "function get onresize() { [native code] }", "set onresize", 1.0, "function set onresize() { [native code] }",),
                ("onscroll", False, True, False, True, True, False, "get onscroll", 0.0, "function get onscroll() { [native code] }", "set onscroll", 1.0, "function set onscroll() { [native code] }",),
                ("onscrollend", False, True, False, True, True, False, "get onscrollend", 0.0, "function get onscrollend() { [native code] }", "set onscrollend", 1.0, "function set onscrollend() { [native code] }",),
                ("onsecuritypolicyviolation", False, True, False, True, True, False, "get onsecuritypolicyviolation", 0.0, "function get onsecuritypolicyviolation() { [native code] }", "set onsecuritypolicyviolation", 1.0, "function set onsecuritypolicyviolation() { [native code] }",),
                ("onseeked", False, True, False, True, True, False, "get onseeked", 0.0, "function get onseeked() { [native code] }", "set onseeked", 1.0, "function set onseeked() { [native code] }",),
                ("onseeking", False, True, False, True, True, False, "get onseeking", 0.0, "function get onseeking() { [native code] }", "set onseeking", 1.0, "function set onseeking() { [native code] }",),
                ("onselect", False, True, False, True, True, False, "get onselect", 0.0, "function get onselect() { [native code] }", "set onselect", 1.0, "function set onselect() { [native code] }",),
                ("onslotchange", False, True, False, True, True, False, "get onslotchange", 0.0, "function get onslotchange() { [native code] }", "set onslotchange", 1.0, "function set onslotchange() { [native code] }",),
                ("onstalled", False, True, False, True, True, False, "get onstalled", 0.0, "function get onstalled() { [native code] }", "set onstalled", 1.0, "function set onstalled() { [native code] }",),
                ("onsubmit", False, True, False, True, True, False, "get onsubmit", 0.0, "function get onsubmit() { [native code] }", "set onsubmit", 1.0, "function set onsubmit() { [native code] }",),
                ("onsuspend", False, True, False, True, True, False, "get onsuspend", 0.0, "function get onsuspend() { [native code] }", "set onsuspend", 1.0, "function set onsuspend() { [native code] }",),
                ("ontimeupdate", False, True, False, True, True, False, "get ontimeupdate", 0.0, "function get ontimeupdate() { [native code] }", "set ontimeupdate", 1.0, "function set ontimeupdate() { [native code] }",),
                ("ontoggle", False, True, False, True, True, False, "get ontoggle", 0.0, "function get ontoggle() { [native code] }", "set ontoggle", 1.0, "function set ontoggle() { [native code] }",),
                ("onvolumechange", False, True, False, True, True, False, "get onvolumechange", 0.0, "function get onvolumechange() { [native code] }", "set onvolumechange", 1.0, "function set onvolumechange() { [native code] }",),
                ("onwaiting", False, True, False, True, True, False, "get onwaiting", 0.0, "function get onwaiting() { [native code] }", "set onwaiting", 1.0, "function set onwaiting() { [native code] }",),
                ("onwebkitanimationend", False, True, False, True, True, False, "get onwebkitanimationend", 0.0, "function get onwebkitanimationend() { [native code] }", "set onwebkitanimationend", 1.0, "function set onwebkitanimationend() { [native code] }",),
                ("onwebkitanimationiteration", False, True, False, True, True, False, "get onwebkitanimationiteration", 0.0, "function get onwebkitanimationiteration() { [native code] }", "set onwebkitanimationiteration", 1.0, "function set onwebkitanimationiteration() { [native code] }",),
                ("onwebkitanimationstart", False, True, False, True, True, False, "get onwebkitanimationstart", 0.0, "function get onwebkitanimationstart() { [native code] }", "set onwebkitanimationstart", 1.0, "function set onwebkitanimationstart() { [native code] }",),
                ("onwebkittransitionend", False, True, False, True, True, False, "get onwebkittransitionend", 0.0, "function get onwebkittransitionend() { [native code] }", "set onwebkittransitionend", 1.0, "function set onwebkittransitionend() { [native code] }",),
                ("onwheel", False, True, False, True, True, False, "get onwheel", 0.0, "function get onwheel() { [native code] }", "set onwheel", 1.0, "function set onwheel() { [native code] }",),
                ("onauxclick", False, True, False, True, True, False, "get onauxclick", 0.0, "function get onauxclick() { [native code] }", "set onauxclick", 1.0, "function set onauxclick() { [native code] }",),
                ("ongotpointercapture", False, True, False, True, True, False, "get ongotpointercapture", 0.0, "function get ongotpointercapture() { [native code] }", "set ongotpointercapture", 1.0, "function set ongotpointercapture() { [native code] }",),
                ("onlostpointercapture", False, True, False, True, True, False, "get onlostpointercapture", 0.0, "function get onlostpointercapture() { [native code] }", "set onlostpointercapture", 1.0, "function set onlostpointercapture() { [native code] }",),
                ("onpointerdown", False, True, False, True, True, False, "get onpointerdown", 0.0, "function get onpointerdown() { [native code] }", "set onpointerdown", 1.0, "function set onpointerdown() { [native code] }",),
                ("onpointermove", False, True, False, True, True, False, "get onpointermove", 0.0, "function get onpointermove() { [native code] }", "set onpointermove", 1.0, "function set onpointermove() { [native code] }",),
                ("onpointerup", False, True, False, True, True, False, "get onpointerup", 0.0, "function get onpointerup() { [native code] }", "set onpointerup", 1.0, "function set onpointerup() { [native code] }",),
                ("onpointercancel", False, True, False, True, True, False, "get onpointercancel", 0.0, "function get onpointercancel() { [native code] }", "set onpointercancel", 1.0, "function set onpointercancel() { [native code] }",),
                ("onpointerover", False, True, False, True, True, False, "get onpointerover", 0.0, "function get onpointerover() { [native code] }", "set onpointerover", 1.0, "function set onpointerover() { [native code] }",),
                ("onpointerout", False, True, False, True, True, False, "get onpointerout", 0.0, "function get onpointerout() { [native code] }", "set onpointerout", 1.0, "function set onpointerout() { [native code] }",),
                ("onpointerenter", False, True, False, True, True, False, "get onpointerenter", 0.0, "function get onpointerenter() { [native code] }", "set onpointerenter", 1.0, "function set onpointerenter() { [native code] }",),
                ("onpointerleave", False, True, False, True, True, False, "get onpointerleave", 0.0, "function get onpointerleave() { [native code] }", "set onpointerleave", 1.0, "function set onpointerleave() { [native code] }",),
                ("onselectstart", False, True, False, True, True, False, "get onselectstart", 0.0, "function get onselectstart() { [native code] }", "set onselectstart", 1.0, "function set onselectstart() { [native code] }",),
                ("onselectionchange", False, True, False, True, True, False, "get onselectionchange", 0.0, "function get onselectionchange() { [native code] }", "set onselectionchange", 1.0, "function set onselectionchange() { [native code] }",),
                ("onanimationcancel", False, True, False, True, True, False, "get onanimationcancel", 0.0, "function get onanimationcancel() { [native code] }", "set onanimationcancel", 1.0, "function set onanimationcancel() { [native code] }",),
                ("onanimationend", False, True, False, True, True, False, "get onanimationend", 0.0, "function get onanimationend() { [native code] }", "set onanimationend", 1.0, "function set onanimationend() { [native code] }",),
                ("onanimationiteration", False, True, False, True, True, False, "get onanimationiteration", 0.0, "function get onanimationiteration() { [native code] }", "set onanimationiteration", 1.0, "function set onanimationiteration() { [native code] }",),
                ("onanimationstart", False, True, False, True, True, False, "get onanimationstart", 0.0, "function get onanimationstart() { [native code] }", "set onanimationstart", 1.0, "function set onanimationstart() { [native code] }",),
                ("ontransitionrun", False, True, False, True, True, False, "get ontransitionrun", 0.0, "function get ontransitionrun() { [native code] }", "set ontransitionrun", 1.0, "function set ontransitionrun() { [native code] }",),
                ("ontransitionstart", False, True, False, True, True, False, "get ontransitionstart", 0.0, "function get ontransitionstart() { [native code] }", "set ontransitionstart", 1.0, "function set ontransitionstart() { [native code] }",),
                ("ontransitionend", False, True, False, True, True, False, "get ontransitionend", 0.0, "function get ontransitionend() { [native code] }", "set ontransitionend", 1.0, "function set ontransitionend() { [native code] }",),
                ("ontransitioncancel", False, True, False, True, True, False, "get ontransitioncancel", 0.0, "function get ontransitioncancel() { [native code] }", "set ontransitioncancel", 1.0, "function set ontransitioncancel() { [native code] }",),
                ("onbeforexrselect", False, True, False, True, True, False, "get onbeforexrselect", 0.0, "function get onbeforexrselect() { [native code] }", "set onbeforexrselect", 1.0, "function set onbeforexrselect() { [native code] }",),
                ("onafterprint", False, True, False, True, True, False, "get onafterprint", 0.0, "function get onafterprint() { [native code] }", "set onafterprint", 1.0, "function set onafterprint() { [native code] }",),
                ("onbeforeprint", False, True, False, True, True, False, "get onbeforeprint", 0.0, "function get onbeforeprint() { [native code] }", "set onbeforeprint", 1.0, "function set onbeforeprint() { [native code] }",),
                ("onbeforeunload", False, True, False, True, True, False, "get onbeforeunload", 0.0, "function get onbeforeunload() { [native code] }", "set onbeforeunload", 1.0, "function set onbeforeunload() { [native code] }",),
                ("onhashchange", False, True, False, True, True, False, "get onhashchange", 0.0, "function get onhashchange() { [native code] }", "set onhashchange", 1.0, "function set onhashchange() { [native code] }",),
                ("onlanguagechange", False, True, False, True, True, False, "get onlanguagechange", 0.0, "function get onlanguagechange() { [native code] }", "set onlanguagechange", 1.0, "function set onlanguagechange() { [native code] }",),
                ("onmessage", False, True, False, True, True, False, "get onmessage", 0.0, "function get onmessage() { [native code] }", "set onmessage", 1.0, "function set onmessage() { [native code] }",),
                ("onmessageerror", False, True, False, True, True, False, "get onmessageerror", 0.0, "function get onmessageerror() { [native code] }", "set onmessageerror", 1.0, "function set onmessageerror() { [native code] }",),
                ("onoffline", False, True, False, True, True, False, "get onoffline", 0.0, "function get onoffline() { [native code] }", "set onoffline", 1.0, "function set onoffline() { [native code] }",),
                ("ononline", False, True, False, True, True, False, "get ononline", 0.0, "function get ononline() { [native code] }", "set ononline", 1.0, "function set ononline() { [native code] }",),
                ("onpagehide", False, True, False, True, True, False, "get onpagehide", 0.0, "function get onpagehide() { [native code] }", "set onpagehide", 1.0, "function set onpagehide() { [native code] }",),
                ("onpageshow", False, True, False, True, True, False, "get onpageshow", 0.0, "function get onpageshow() { [native code] }", "set onpageshow", 1.0, "function set onpageshow() { [native code] }",),
                ("onpopstate", False, True, False, True, True, False, "get onpopstate", 0.0, "function get onpopstate() { [native code] }", "set onpopstate", 1.0, "function set onpopstate() { [native code] }",),
                ("onrejectionhandled", False, True, False, True, True, False, "get onrejectionhandled", 0.0, "function get onrejectionhandled() { [native code] }", "set onrejectionhandled", 1.0, "function set onrejectionhandled() { [native code] }",),
                ("onstorage", False, True, False, True, True, False, "get onstorage", 0.0, "function get onstorage() { [native code] }", "set onstorage", 1.0, "function set onstorage() { [native code] }",),
                ("onunhandledrejection", False, True, False, True, True, False, "get onunhandledrejection", 0.0, "function get onunhandledrejection() { [native code] }", "set onunhandledrejection", 1.0, "function set onunhandledrejection() { [native code] }",),
                ("onunload", False, True, False, True, True, False, "get onunload", 0.0, "function get onunload() { [native code] }", "set onunload", 1.0, "function set onunload() { [native code] }",),
                ("isSecureContext", False, True, False, True, True, False, "get isSecureContext", 0.0, "function get isSecureContext() { [native code] }", "", 0.0, "",),
                ("crossOriginIsolated", False, True, False, True, True, False, "get crossOriginIsolated", 0.0, "function get crossOriginIsolated() { [native code] }", "", 0.0, "",),
                ("scheduler", False, True, False, True, True, False, "get scheduler", 0.0, "function get scheduler() { [native code] }", "set scheduler", 1.0, "function set scheduler() { [native code] }",),
                ("performance", False, True, False, True, True, False, "get performance", 0.0, "function get performance() { [native code] }", "set performance", 1.0, "function set performance() { [native code] }",),
                ("trustedTypes", False, True, False, True, True, False, "get trustedTypes", 0.0, "function get trustedTypes() { [native code] }", "", 0.0, "",),
                ("crypto", False, True, False, True, True, False, "get crypto", 0.0, "function get crypto() { [native code] }", "", 0.0, "",),
                ("indexedDB", False, True, False, True, True, False, "get indexedDB", 0.0, "function get indexedDB() { [native code] }", "", 0.0, "",),
                ("localStorage", False, True, False, True, True, False, "get localStorage", 0.0, "function get localStorage() { [native code] }", "", 0.0, "",),
                ("sessionStorage", False, True, False, True, True, False, "get sessionStorage", 0.0, "function get sessionStorage() { [native code] }", "", 0.0, "",),
                ("alert", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("atob", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("blur", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("btoa", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("cancelAnimationFrame", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("cancelIdleCallback", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("captureEvents", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("clearInterval", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("clearTimeout", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("close", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("confirm", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("createImageBitmap", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("fetch", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("find", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("focus", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("getComputedStyle", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("getSelection", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("matchMedia", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("moveBy", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("moveTo", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("open", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("postMessage", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("print", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("prompt", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("queueMicrotask", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("releaseEvents", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("reportError", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("requestAnimationFrame", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("requestIdleCallback", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("resizeBy", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("resizeTo", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("scroll", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("scrollBy", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("scrollTo", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("setInterval", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("setTimeout", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("stop", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("structuredClone", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitCancelAnimationFrame", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitRequestAnimationFrame", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Temporal", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SuppressedError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DisposableStack", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AsyncDisposableStack", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Float16Array", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebAssembly", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("chrome", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("crashReport", False, True, False, True, True, False, "get crashReport", 0.0, "function get crashReport() { [native code] }", "", 0.0, "",),
                ("cookieStore", False, True, False, True, True, False, "get cookieStore", 0.0, "function get cookieStore() { [native code] }", "", 0.0, "",),
                ("ondevicemotion", False, True, False, True, True, False, "get ondevicemotion", 0.0, "function get ondevicemotion() { [native code] }", "set ondevicemotion", 1.0, "function set ondevicemotion() { [native code] }",),
                ("ondeviceorientation", False, True, False, True, True, False, "get ondeviceorientation", 0.0, "function get ondeviceorientation() { [native code] }", "set ondeviceorientation", 1.0, "function set ondeviceorientation() { [native code] }",),
                ("ondeviceorientationabsolute", False, True, False, True, True, False, "get ondeviceorientationabsolute", 0.0, "function get ondeviceorientationabsolute() { [native code] }", "set ondeviceorientationabsolute", 1.0, "function set ondeviceorientationabsolute() { [native code] }",),
                ("onpointerrawupdate", False, True, False, True, True, False, "get onpointerrawupdate", 0.0, "function get onpointerrawupdate() { [native code] }", "set onpointerrawupdate", 1.0, "function set onpointerrawupdate() { [native code] }",),
                ("caches", False, True, False, True, True, False, "get caches", 0.0, "function get caches() { [native code] }", "", 0.0, "",),
                ("documentPictureInPicture", False, True, False, True, True, False, "get documentPictureInPicture", 0.0, "function get documentPictureInPicture() { [native code] }", "", 0.0, "",),
                ("sharedStorage", False, True, False, True, True, False, "get sharedStorage", 0.0, "function get sharedStorage() { [native code] }", "", 0.0, "",),
                ("AbsoluteOrientationSensor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Accelerometer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioDecoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioEncoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioWorklet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BatteryManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Cache", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CacheStorage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Clipboard", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ClipboardChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ClipboardItem", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CookieChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CookieStore", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CookieStoreManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CreateMonitor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Credential", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CredentialsContainer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CryptoKey", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DeviceMotionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DeviceMotionEventAcceleration", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DeviceMotionEventRotationRate", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DeviceOrientationEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FederatedCredential", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPU", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUAdapter", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUAdapterInfo", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUBindGroup", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUBindGroupLayout", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUBuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUBufferUsage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUCanvasContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUColorWrite", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUCommandBuffer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUCommandEncoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUCompilationInfo", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUCompilationMessage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUComputePassEncoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUComputePipeline", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUDevice", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUDeviceLostInfo", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUExternalTexture", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUInternalError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUMapMode", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUOutOfMemoryError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUPipelineError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUPipelineLayout", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUQuerySet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUQueue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPURenderBundle", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPURenderBundleEncoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPURenderPassEncoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPURenderPipeline", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUSampler", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUShaderModule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUShaderStage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUSupportedFeatures", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUSupportedLimits", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUTexture", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUTextureUsage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUTextureView", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUUncapturedErrorEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GPUValidationError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("GravitySensor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Gyroscope", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IdleDetector", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ImageCapture", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ImageDecoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ImageTrack", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ImageTrackList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Keyboard", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("KeyboardLayoutMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LinearAccelerationSensor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIAccess", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIConnectionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIInput", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIInputMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIMessageEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIOutput", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIOutputMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MIDIPort", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaDeviceInfo", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaDevices", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaKeyMessageEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaKeySession", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaKeyStatusMap", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaKeySystemAccess", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaKeys", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigationPreloadManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigatorManagedData", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OrientationSensor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PasswordCredential", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ProtectedAudience", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RelativeOrientationSensor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ScreenDetailed", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ScreenDetails", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Sensor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SensorErrorEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ServiceWorkerRegistration", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StorageManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SubtleCrypto", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VideoDecoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VideoEncoder", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("VirtualKeyboard", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WGSLLanguageFeatures", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebTransport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebTransportBidirectionalStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebTransportDatagramDuplexStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebTransportError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Worklet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRDOMOverlayState", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRWebGLBinding", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AudioPlaybackStats", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AuthenticatorAssertionResponse", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AuthenticatorAttestationResponse", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("AuthenticatorResponse", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PublicKeyCredential", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BarcodeDetector", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Bluetooth", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BluetoothCharacteristicProperties", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BluetoothDevice", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BluetoothRemoteGATTCharacteristic", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BluetoothRemoteGATTDescriptor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BluetoothRemoteGATTServer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BluetoothRemoteGATTService", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CaptureController", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CrashReportContext", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DevicePosture", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DigitalCredential", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DocumentPictureInPicture", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("EyeDropper", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FetchLaterResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FileSystemDirectoryHandle", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FileSystemFileHandle", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FileSystemHandle", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FileSystemWritableFileStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FileSystemObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FontData", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FragmentDirective", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HID", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HIDConnectionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HIDDevice", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HIDInputReportEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IdentityCredential", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IdentityCredentialError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IdentityProvider", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NavigatorLogin", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LanguageDetector", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LanguageModel", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Lock", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LockManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ServiceWorker", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ServiceWorkerContainer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NotRestoredReasonDetails", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NotRestoredReasons", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OTPCredential", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PaymentAddress", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PaymentRequest", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PaymentRequestUpdateEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PaymentResponse", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PaymentManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PaymentMethodChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Presentation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PresentationAvailability", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PresentationConnection", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PresentationConnectionAvailableEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PresentationConnectionCloseEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PresentationConnectionList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PresentationReceiver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PresentationRequest", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PressureObserver", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PressureRecord", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Serial", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SerialPort", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechRecognitionPhrase", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StorageBucket", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("StorageBucketManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Summarizer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Translator", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USB", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBAlternateInterface", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBConfiguration", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBConnectionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBDevice", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBEndpoint", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBInTransferResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBInterface", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBIsochronousInTransferPacket", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBIsochronousInTransferResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBIsochronousOutTransferPacket", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBIsochronousOutTransferResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("USBOutTransferResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WakeLock", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WakeLockSentinel", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRAnchor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRAnchorSet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRBoundedReferenceSpace", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRCPUDepthInformation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRCamera", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRDepthInformation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRFrame", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRHand", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRHitTestResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRHitTestSource", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRInputSource", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRInputSourceArray", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRInputSourceEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRInputSourcesChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRJointPose", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRJointSpace", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRLightEstimate", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRLightProbe", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRPose", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRRay", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRReferenceSpace", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRReferenceSpaceEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRRenderState", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRRigidTransform", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRSession", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRSessionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRSpace", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRSystem", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRTransientInputHitTestResult", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRTransientInputHitTestSource", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRView", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRViewerPose", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRViewport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRWebGLDepthInformation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRWebGLLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRCompositionLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRProjectionLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRCubeLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRCylinderLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XREquirectLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRLayerEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRQuadLayer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRSubImage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRWebGLSubImage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRPlane", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRPlaneSet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XRVisibilityMaskChangeEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("XSLTProcessor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("fetchLater", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("getScreenDetails", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("queryLocalFonts", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("showDirectoryPicker", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("showOpenFilePicker", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("showSaveFilePicker", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("originAgentCluster", False, True, False, True, True, False, "get originAgentCluster", 0.0, "function get originAgentCluster() { [native code] }", "", 0.0, "",),
                ("viewport", False, True, False, True, True, False, "get viewport", 0.0, "function get viewport() { [native code] }", "set viewport", 1.0, "function set viewport() { [native code] }",),
                ("onpageswap", False, True, False, True, True, False, "get onpageswap", 0.0, "function get onpageswap() { [native code] }", "set onpageswap", 1.0, "function set onpageswap() { [native code] }",),
                ("credentialless", False, True, False, True, True, False, "get credentialless", 0.0, "function get credentialless() { [native code] }", "", 0.0, "",),
                ("fence", False, True, False, True, True, False, "get fence", 0.0, "function get fence() { [native code] }", "", 0.0, "",),
                ("launchQueue", False, True, False, True, True, False, "get launchQueue", 0.0, "function get launchQueue() { [native code] }", "", 0.0, "",),
                ("speechSynthesis", False, True, False, True, True, False, "get speechSynthesis", 0.0, "function get speechSynthesis() { [native code] }", "", 0.0, "",),
                ("onscrollsnapchange", False, True, False, True, True, False, "get onscrollsnapchange", 0.0, "function get onscrollsnapchange() { [native code] }", "set onscrollsnapchange", 1.0, "function set onscrollsnapchange() { [native code] }",),
                ("onscrollsnapchanging", False, True, False, True, True, False, "get onscrollsnapchanging", 0.0, "function get onscrollsnapchanging() { [native code] }", "set onscrollsnapchanging", 1.0, "function set onscrollsnapchanging() { [native code] }",),
                ("ongamepadconnected", False, True, False, True, True, False, "get ongamepadconnected", 0.0, "function get ongamepadconnected() { [native code] }", "set ongamepadconnected", 1.0, "function set ongamepadconnected() { [native code] }",),
                ("ongamepaddisconnected", False, True, False, True, True, False, "get ongamepaddisconnected", 0.0, "function get ongamepaddisconnected() { [native code] }", "set ongamepaddisconnected", 1.0, "function set ongamepaddisconnected() { [native code] }",),
                ("AnimationTrigger", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BackgroundFetchManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BackgroundFetchRecord", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BackgroundFetchRegistration", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("BluetoothUUID", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSFontFeatureValuesRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSFunctionDeclarations", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSFunctionDescriptors", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSFunctionRule", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CSSPseudoElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("ChapterInformation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("CropTarget", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("DocumentPictureInPictureEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Fence", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("FencedFrameConfig", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLFencedFrameElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLGeolocationElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("HTMLUserMediaElement", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("IntegrityViolationReportBody", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("InteractionContentfulPaint", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceSoftNavigation", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LaunchParams", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("LaunchQueue", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaMetadata", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("MediaSession", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("NodeRange", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("OpaqueRange", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Notification", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Origin", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PageSwapEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceLongAnimationFrameTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PerformanceScriptTiming", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCDataChannel", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PeriodicSyncManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Profiler", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PushManager", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PushSubscription", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("PushSubscriptionOptions", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("QuotaExceededError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RTCRtpScriptTransform", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RemotePlayback", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("RestrictionTarget", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Sanitizer", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedStorage", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedStorageWorklet", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedStorageAppendMethod", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedStorageClearMethod", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedStorageDeleteMethod", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedStorageModifierMethod", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedStorageSetMethod", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SharedWorker", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SnapEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechGrammar", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechGrammarList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechRecognition", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechRecognitionErrorEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechRecognitionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechSynthesis", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechSynthesisErrorEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechSynthesisEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechSynthesisUtterance", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("SpeechSynthesisVoice", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TimelineTrigger", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TimelineTriggerRange", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("TimelineTriggerRangeList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("Viewport", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebSocketError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("WebSocketStream", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitSpeechGrammar", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitSpeechGrammarList", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitSpeechRecognition", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitSpeechRecognitionError", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitSpeechRecognitionEvent", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitRequestFileSystem", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("webkitResolveLocalFileSystemURL", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
            ):
                value_32 = _Cell(value_31[0])
                value_33 = _Cell(value_31[1])
                value_34 = _Cell(value_31[2])
                value_35 = _Cell(value_31[3])
                value_36 = _Cell(value_31[4])
                value_37 = _Cell(value_31[5])
                value_38 = _Cell(value_31[6])
                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_40 = _Cell(value_39)
                value_41 = _Cell(value_31[7])
                value_42 = _Cell(value_31[8])
                value_43 = _Cell(value_31[9])
                value_44 = _Cell(value_31[10])
                value_45 = _Cell(value_31[11])
                value_46 = _Cell(value_31[12])
                value_47 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, value_32, value_33, value_34, value_35, value_36, value_37, value_38, value_40, value_41, value_42, value_43, value_44, value_45, value_46)
                value_48 = _Cell(value_47)
                value_4.append(value_48)
            value_49 = _Vector(value_4, 1240)
            local_t2p_l16_0ee134e0ea_49 = _Cell(value_49)
            value_51 = local_t2p_l16_0ee134e0ea_49
            value_52 = value_51
            return value_52
        else:
            pass
        value_53 = local_t2p_l15_c11a0aeb31_0
        value_54 = value_53 == "Window.prototype"
        if value_54:
            value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
            value_56 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "TEMPORARY", False, True, False, False, False, True, value_55, "", 0.0, "", "", 0.0, "", True)
            value_57 = _Cell(value_56)
            value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 1.0, True)
            value_59 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "PERSISTENT", False, True, False, False, False, True, value_58, "", 0.0, "", "", 0.0, "", True)
            value_60 = _Cell(value_59)
            value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_62 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "constructor", False, False, True, True, False, False, value_61, "", 0.0, "", "", 0.0, "", True)
            value_63 = _Cell(value_62)
            value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "Window", True)
            value_65 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "toStringTag", True, False, False, True, False, True, value_64, "", 0.0, "", "", 0.0, "", True)
            value_66 = _Cell(value_65)
            value_67 = _Vector([value_57, value_60, value_63, value_66], 4)
            local_t2p_l17_abcbcd630c_67 = _Cell(value_67)
            value_69 = local_t2p_l17_abcbcd630c_67
            value_70 = value_69
            return value_70
        else:
            pass
        value_71 = local_t2p_l15_c11a0aeb31_0
        value_72 = value_71 == "WindowProperties"
        if value_72:
            value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "WindowProperties", True)
            value_74 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "toStringTag", True, False, False, True, False, True, value_73, "", 0.0, "", "", 0.0, "", True)
            value_75 = _Cell(value_74)
            value_76 = _Vector([value_75], 1)
            local_t2p_l18_8601e4b9fd_76 = _Cell(value_76)
            value_78 = local_t2p_l18_8601e4b9fd_76
            value_79 = value_78
            return value_79
        else:
            pass
        value_80 = local_t2p_l15_c11a0aeb31_0
        value_81 = value_80 == "EventTarget.prototype"
        if value_81:
            value_82 = []
            for value_83 in (
                ("addEventListener", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("dispatchEvent", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("removeEventListener", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("when", False, True, True, True, False, False, "", 0.0, "", "", 0.0, "",),
                ("constructor", False, False, True, True, False, False, "", 0.0, "", "", 0.0, "",),
            ):
                value_84 = _Cell(value_83[0])
                value_85 = _Cell(value_83[1])
                value_86 = _Cell(value_83[2])
                value_87 = _Cell(value_83[3])
                value_88 = _Cell(value_83[4])
                value_89 = _Cell(value_83[5])
                value_90 = _Cell(value_83[6])
                value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
                value_92 = _Cell(value_91)
                value_93 = _Cell(value_83[7])
                value_94 = _Cell(value_83[8])
                value_95 = _Cell(value_83[9])
                value_96 = _Cell(value_83[10])
                value_97 = _Cell(value_83[11])
                value_98 = _Cell(value_83[12])
                value_99 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, value_84, value_85, value_86, value_87, value_88, value_89, value_90, value_92, value_93, value_94, value_95, value_96, value_97, value_98)
                value_100 = _Cell(value_99)
                value_82.append(value_100)
            value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "EventTarget", True)
            value_102 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "toStringTag", True, False, False, True, False, True, value_101, "", 0.0, "", "", 0.0, "", True)
            value_103 = _Cell(value_102)
            value_82.append(value_103)
            value_104 = _Vector(value_82, 6)
            local_t2p_l19_4c1a73dcb3_104 = _Cell(value_104)
            value_106 = local_t2p_l19_4c1a73dcb3_104
            value_107 = value_106
            return value_107
        else:
            pass
        value_108 = local_t2p_l15_c11a0aeb31_0
        value_109 = value_108 == "Window.constructor"
        if value_109:
            value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
            value_111 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "length", False, False, False, True, False, True, value_110, "", 0.0, "", "", 0.0, "", True)
            value_112 = _Cell(value_111)
            value_113 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "Window", True)
            value_114 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "name", False, False, False, True, False, True, value_113, "", 0.0, "", "", 0.0, "", True)
            value_115 = _Cell(value_114)
            value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_117 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "prototype", False, False, False, False, False, False, value_116, "", 0.0, "", "", 0.0, "", True)
            value_118 = _Cell(value_117)
            value_119 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
            value_120 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "TEMPORARY", False, True, False, False, False, True, value_119, "", 0.0, "", "", 0.0, "", True)
            value_121 = _Cell(value_120)
            value_122 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 1.0, True)
            value_123 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "PERSISTENT", False, True, False, False, False, True, value_122, "", 0.0, "", "", 0.0, "", True)
            value_124 = _Cell(value_123)
            value_125 = _Vector([value_112, value_115, value_118, value_121, value_124], 5)
            local_t2p_l20_414de710bd_125 = _Cell(value_125)
            value_127 = local_t2p_l20_414de710bd_125
            value_128 = value_127
            return value_128
        else:
            pass
        value_129 = local_t2p_l15_c11a0aeb31_0
        value_130 = value_129 == "EventTarget.constructor"
        if value_130:
            value_131 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumber_15964____f5eba56b30(state, 0.0, True)
            value_132 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "length", False, False, False, True, False, True, value_131, "", 0.0, "", "", 0.0, "", True)
            value_133 = _Cell(value_132)
            value_134 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsString_16052____3ab1f08b20(state, "EventTarget", True)
            value_135 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "name", False, False, False, True, False, True, value_134, "", 0.0, "", "", 0.0, "", True)
            value_136 = _Cell(value_135)
            value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsUndefined_15824____c76ca8912b(state)
            value_138 = fn_t2p_rt_browser_window_metadata_ts_row_51_b041a7ead7(state, "prototype", False, False, False, False, False, False, value_137, "", 0.0, "", "", 0.0, "", True)
            value_139 = _Cell(value_138)
            value_140 = _Vector([value_133, value_136, value_139], 3)
            local_t2p_l21_5df930dc86_140 = _Cell(value_140)
            value_142 = local_t2p_l21_5df930dc86_140
            value_143 = value_142
            return value_143
        else:
            pass
        value_144 = _Vector([], 0)
        local_t2p_l22_ac72df1520_144 = _Cell(value_144)
        value_146 = local_t2p_l22_ac72df1520_144
        value_147 = value_146
        return value_147
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
