# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_css_document_ts_SheetBind_f283e8514c(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f6373735f646f63756d656e745f7473_s536865657442696e64696e675f343135"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_node_545ea53846(self):
        return self._cell(0)

    @property
    def _slot_href_fea45fa70a(self):
        return self._cell(1)

    @property
    def _slot_rel_68b076be5b(self):
        return self._cell(2)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(3)

    @property
    def _slot_disabled_17eb3c0168(self):
        return self._cell(4)

_linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec = False
def fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, local_t2p_l0_f2d30b3280_0, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_css_document_ts_text_503__834878fcec"
    if not _by_value:
        local_t2p_l0_f2d30b3280_0 = local_t2p_l0_f2d30b3280_0._value if not local_t2p_l0_f2d30b3280_0._state else local_t2p_l0_f2d30b3280_0.get()
    global _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_css_document_ts_text_503__834878fcec = True
    try:
        value_2 = local_t2p_l0_f2d30b3280_0
        value_3 = value_2.tag
        value_4 = value_3 == 4
        if value_4:
            value_5 = local_t2p_l0_f2d30b3280_0
            if value_5.tag != 4:
                raise PortableFault(1, None)
            value_6 = (value_5._payload[0] if type(value_5._payload) is tuple else value_5._payload[0].get())
            return value_6
        else:
            pass
        value_7 = local_t2p_l0_f2d30b3280_0
        value_8 = value_7.tag
        value_9 = value_8 == 1
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l0_f2d30b3280_0
            value_12 = value_11.tag
            value_13 = value_12 == 0
            value_10 = value_13
        if value_10:
            return ""
        else:
            pass
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: original stylesheet binding requires text", True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347 = False
def fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347"
    if not _by_value:
        local_t2p_l1_135d58562b_0 = local_t2p_l1_135d58562b_0._value if not local_t2p_l1_135d58562b_0._state else local_t2p_l1_135d58562b_0.get()
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l3_4724bf89c3_2 = local_t2p_l3_4724bf89c3_2._value if not local_t2p_l3_4724bf89c3_2._state else local_t2p_l3_4724bf89c3_2.get()
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347, unit_683cb9785c52, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_bc6bfd611a40, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347:
        from pcc_web.runtime.units.runtime_source import browser_animation_css_045e3ced04 as unit_683cb9785c52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_browser_css_document_ts_jsBrowser_0ab36e8347 = True
    try:
        value_5 = local_t2p_l2_2f5406a576_1
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "resources", True)
        local_t2p_l5_b0cb50bf84_6 = value_6
        value_8 = _Vector([], 0)
        local_t2p_l6_67104717c4_8 = _Cell(value_8)
        value_10 = local_t2p_l6_67104717c4_8
        value_11 = value_10
        local_t2p_l7_cf2c831fd4_11 = value_11
        value_13 = local_t2p_l1_135d58562b_0
        if value_13 is None:
            raise PortableFault(1, None)
        value_14 = value_13._value if not value_13._state else value_13.get()
        value_15 = (value_14._fields[0].get() if value_14._addressed & (1 << 0) else value_14._fields[0])
        if value_15 is None:
            raise PortableFault(1, None)
        value_16 = value_15._value if not value_15._state else value_15.get()
        value_17 = (value_16._fields[1].get() if value_16._addressed & (1 << 1) else value_16._fields[1])
        if value_17 is None:
            raise PortableFault(1, None)
        value_18 = value_17._value if not value_17._state else value_17.get()
        value_19 = (value_18._fields[0].get() if value_18._addressed & (1 << 0) else value_18._fields[0])
        local_t2p_l8_73d7c64049_19 = value_19
        local_t2p_l9_48b1474cb7_20 = _Cell(False)
        local_t2p_l10_bfb1783f2d_21 = 0.0
        while True:
            value_23 = local_t2p_l10_bfb1783f2d_21
            value_24 = local_t2p_l3_4724bf89c3_2
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
            if value_26 is None:
                raise PortableFault(1, None)
            value_27 = value_26._value if not value_26._state else value_26.get()
            value_28 = len(value_27.cells)
            value_29 = int(value_28) & ((1 << 64) - 1)
            value_30 = float(value_29)
            value_31 = value_23 < value_30
            value_32 = value_31
            if not value_32:
                break
            try:
                value_33 = -(1.0)
                local_t2p_l11_3de17e38ad_33 = value_33
                local_t2p_l12_ce5cecb714_34 = 0.0
                while True:
                    value_36 = local_t2p_l12_ce5cecb714_34
                    value_37 = local_t2p_l5_b0cb50bf84_6
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsArrayLength_63490____8da7bc9378(state, value_37, True)
                    value_39 = value_36 < value_38
                    value_40 = value_39
                    if not value_40:
                        break
                    try:
                        value_41 = local_t2p_l5_b0cb50bf84_6
                        value_42 = local_t2p_l12_ce5cecb714_34
                        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_41, value_42, True)
                        local_t2p_l13_7c5e0b83ce_43 = value_43
                        value_45 = local_t2p_l13_7c5e0b83ce_43
                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "path", True)
                        value_47 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_46, True)
                        value_48 = local_t2p_l3_4724bf89c3_2
                        if value_48 is None:
                            raise PortableFault(1, None)
                        value_49 = value_48._value if not value_48._state else value_48.get()
                        value_50 = (value_49._fields[1].get() if value_49._addressed & (1 << 1) else value_49._fields[1])
                        if value_50 is None:
                            raise PortableFault(1, None)
                        value_51 = value_50._value if not value_50._state else value_50.get()
                        value_52 = local_t2p_l10_bfb1783f2d_21
                        value_53 = value_52
                        if math.isnan(value_53):
                            value_53 = 0
                        elif math.isinf(value_53):
                            value_53 = ((1 << 64) - 1) if value_53 > 0 else 0
                        else:
                            value_53 = int(value_53)
                        value_54 = int(value_53) & ((1 << 64) - 1)
                        if value_54 < 0 or value_54 >= len(value_51.cells):
                            raise PortableFault(1, None)
                        value_55 = value_51.cells[value_54]
                        value_55 = value_55._value if not value_55._state else value_55.get()
                        value_56 = value_47 == value_55
                        value_57 = value_56
                        if value_56:
                            value_58 = local_t2p_l13_7c5e0b83ce_43
                            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "rel", True)
                            value_60 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_59, True)
                            value_61 = value_60 == "stylesheet"
                            value_57 = value_61
                        if value_57:
                            value_62 = local_t2p_l12_ce5cecb714_34
                            local_t2p_l11_3de17e38ad_33 = value_62
                        else:
                            pass
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        value_63 = local_t2p_l12_ce5cecb714_34
                        value_64 = value_63 + 1.0
                        local_t2p_l12_ce5cecb714_34 = value_64
                    except _Continue:
                        continue
                    except _Break:
                        break
                value_65 = local_t2p_l11_3de17e38ad_33
                value_66 = value_65 < 0.0
                if value_66:
                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: stylesheet root is not an original document request", True)
                else:
                    pass
                value_68 = local_t2p_l5_b0cb50bf84_6
                value_69 = local_t2p_l11_3de17e38ad_33
                value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetIndex_55979____7dcc1c2aea(state, value_68, value_69, True)
                local_t2p_l14_1e0578a88a_70 = value_70
                value_72 = local_t2p_l14_1e0578a88a_70
                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "node", True)
                local_t2p_l15_c11a0aeb31_73 = value_73
                value_75 = local_t2p_l15_c11a0aeb31_73
                value_76 = value_75.tag
                value_77 = value_76 != 3
                if value_77:
                    value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: stylesheet node identity missing", True)
                    raise _Continue()
                else:
                    pass
                value_79 = local_t2p_l7_cf2c831fd4_11
                if value_79 is None:
                    raise PortableFault(1, None)
                value_80 = value_79._value if not value_79._state else value_79.get()
                value_81 = local_t2p_l15_c11a0aeb31_73
                if value_81.tag != 3:
                    raise PortableFault(1, None)
                value_82 = (value_81._payload[0] if type(value_81._payload) is tuple else value_81._payload[0].get())
                value_83 = local_t2p_l8_73d7c64049_19
                value_84 = local_t2p_l15_c11a0aeb31_73
                if value_84.tag != 3:
                    raise PortableFault(1, None)
                value_85 = (value_84._payload[0] if type(value_84._payload) is tuple else value_84._payload[0].get())
                value_86 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_83, value_85, "href", True)
                value_87 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_86, True)
                value_88 = local_t2p_l8_73d7c64049_19
                value_89 = local_t2p_l15_c11a0aeb31_73
                if value_89.tag != 3:
                    raise PortableFault(1, None)
                value_90 = (value_89._payload[0] if type(value_89._payload) is tuple else value_89._payload[0].get())
                value_91 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_88, value_90, "rel", True)
                value_92 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_91, True)
                value_93 = local_t2p_l8_73d7c64049_19
                value_94 = local_t2p_l15_c11a0aeb31_73
                if value_94.tag != 3:
                    raise PortableFault(1, None)
                value_95 = (value_94._payload[0] if type(value_94._payload) is tuple else value_94._payload[0].get())
                value_96 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_93, value_95, "media", True)
                value_97 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_96, True)
                value_98 = local_t2p_l8_73d7c64049_19
                value_99 = local_t2p_l15_c11a0aeb31_73
                if value_99.tag != 3:
                    raise PortableFault(1, None)
                value_100 = (value_99._payload[0] if type(value_99._payload) is tuple else value_99._payload[0].get())
                value_101 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_98, value_100, "disabled", True)
                value_102 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_101, True)
                value_103 = Type_t2p_rt_browser_css_document_ts_SheetBind_f283e8514c(value_82, value_87, value_92, value_97, value_102)
                local_t2p_l16_0ee134e0ea_103 = _Cell(value_103)
                value_105 = local_t2p_l16_0ee134e0ea_103
                value_106 = value_105
                value_107 = value_80.capacity
                try:
                    value_80.cells.append(_Cell(value_106))
                    value_108 = len(value_80.cells)
                    value_80.capacity = value_107 if value_108 <= value_107 else max(value_108, max(1, value_107 * 2))
                    if value_80.capacity != value_107:
                        value_80.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
                value_109 = local_t2p_l7_cf2c831fd4_11
                if value_109 is None:
                    raise PortableFault(1, None)
                value_110 = value_109._value if not value_109._state else value_109.get()
                value_111 = local_t2p_l10_bfb1783f2d_21
                value_112 = value_111
                if math.isnan(value_112):
                    value_112 = 0
                elif math.isinf(value_112):
                    value_112 = ((1 << 64) - 1) if value_112 > 0 else 0
                else:
                    value_112 = int(value_112)
                value_113 = int(value_112) & ((1 << 64) - 1)
                if value_113 < 0 or value_113 >= len(value_110.cells):
                    raise PortableFault(1, None)
                value_114 = value_110.cells[value_113]
                value_114 = value_114._value if not value_114._state else value_114.get()
                if value_114 is None:
                    raise PortableFault(1, None)
                value_115 = value_114._value if not value_114._state else value_114.get()
                value_116 = (value_115._fields[3].get() if value_115._addressed & (1 << 3) else value_115._fields[3])
                value_117 = value_116 != ""
                value_118 = value_117
                if not value_117:
                    value_119 = local_t2p_l8_73d7c64049_19
                    value_120 = local_t2p_l15_c11a0aeb31_73
                    if value_120.tag != 3:
                        raise PortableFault(1, None)
                    value_121 = (value_120._payload[0] if type(value_120._payload) is tuple else value_120._payload[0].get())
                    value_122 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_119, value_121, "disabled", True)
                    value_123 = value_122.tag
                    value_124 = value_123 != 1
                    value_118 = value_124
                if value_118:
                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: linked stylesheet media/disabled state needs its original owner", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_126 = local_t2p_l10_bfb1783f2d_21
                value_127 = value_126 + 1.0
                local_t2p_l10_bfb1783f2d_21 = value_127
            except _Continue:
                continue
            except _Break:
                break
        value_128 = local_t2p_l7_cf2c831fd4_11
        value_129 = _Cell(value_128)
        value_130 = local_t2p_l8_73d7c64049_19
        value_131 = _Cell(value_130)
        value_132 = local_t2p_l9_48b1474cb7_20
        value_133 = _Cell(value_132)
        def value_134(capture0, capture1, capture2):
            def invoke():
                return fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52(state, capture0, capture1, capture2)
            def clone():
                value_135 = capture0._value if not capture0._state else capture0.get()
                value_136 = _Cell(value_135)
                value_137 = capture1._value if not capture1._state else capture1.get()
                value_138 = _Cell(value_137)
                value_139 = capture2._value if not capture2._state else capture2.get()
                value_140 = _Cell(value_139)
                return value_134(value_136, value_138, value_140)
            return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52), (state, capture0, capture1, capture2,))
        value_141 = value_134(value_129, value_131, value_133)
        local_t2p_l17_abcbcd630c_141 = value_141
        value_143 = local_t2p_l17_abcbcd630c_141
        if value_143 is None:
            raise PortableFault(1, None)
        value_144 = value_143.invoke()
        value_145 = local_t2p_l1_135d58562b_0
        value_146 = local_t2p_l3_4724bf89c3_2
        value_147 = local_t2p_l4_683efe3e44_3
        value_148 = local_t2p_l17_abcbcd630c_141
        value_149 = unit_683cb9785c52.fn_t2p_rt_browser_animation_css_ts_jsBrowse_31f8a6f1fb(state, value_145, value_146, value_147, value_148, True)
        local_t2p_l18_8601e4b9fd_149 = value_149
        value_151 = local_t2p_l8_73d7c64049_19
        if value_151 is None:
            raise PortableFault(1, None)
        value_152 = value_151._value if not value_151._state else value_151.get()
        value_153 = (value_152._fields[6].get() if value_152._addressed & (1 << 6) else value_152._fields[6])
        local_t2p_l19_4c1a73dcb3_153 = value_153
        value_155 = local_t2p_l8_73d7c64049_19
        if value_155 is None:
            raise PortableFault(1, None)
        value_156 = value_155._value if not value_155._state else value_155.get()
        value_157 = (value_156._fields[7].get() if value_156._addressed & (1 << 7) else value_156._fields[7])
        local_t2p_l20_414de710bd_157 = value_157
        value_159 = None
        try:
            value_161 = local_t2p_l8_73d7c64049_19
            if value_161 is None:
                raise PortableFault(1, None)
            value_162 = value_161._value if not value_161._state else value_161.get()
            value_160 = value_162
        except PortableFault as value_163:
            value_159 = value_163
            value_160 = None
        value_164 = local_t2p_l7_cf2c831fd4_11
        value_165 = _Cell(value_164)
        value_166 = local_t2p_l9_48b1474cb7_20
        value_167 = _Cell(value_166)
        value_168 = local_t2p_l19_4c1a73dcb3_153
        value_169 = _Cell(value_168)
        def value_170(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_171 = capture0._value if not capture0._state else capture0.get()
                value_172 = _Cell(value_171)
                value_173 = capture1._value if not capture1._state else capture1.get()
                value_174 = _Cell(value_173)
                value_175 = capture2._value if not capture2._state else capture2.get()
                value_176 = value_175.clone() if value_175 is not None else None
                value_177 = _Cell(value_176)
                return value_170(value_172, value_174, value_177)
            return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07), (state, capture0, capture1, capture2,))
        value_178 = value_170(value_165, value_167, value_169)
        if value_159 is not None:
            raise value_159
        value_160._cell(6).value = value_178
        value_179 = None
        try:
            value_181 = local_t2p_l8_73d7c64049_19
            if value_181 is None:
                raise PortableFault(1, None)
            value_182 = value_181._value if not value_181._state else value_181.get()
            value_180 = value_182
        except PortableFault as value_183:
            value_179 = value_183
            value_180 = None
        value_184 = local_t2p_l7_cf2c831fd4_11
        value_185 = _Cell(value_184)
        value_186 = local_t2p_l8_73d7c64049_19
        value_187 = _Cell(value_186)
        value_188 = local_t2p_l9_48b1474cb7_20
        value_189 = _Cell(value_188)
        value_190 = local_t2p_l20_414de710bd_157
        value_191 = _Cell(value_190)
        def value_192(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_193 = capture0._value if not capture0._state else capture0.get()
                value_194 = _Cell(value_193)
                value_195 = capture1._value if not capture1._state else capture1.get()
                value_196 = _Cell(value_195)
                value_197 = capture2._value if not capture2._state else capture2.get()
                value_198 = _Cell(value_197)
                value_199 = capture3._value if not capture3._state else capture3.get()
                value_200 = value_199.clone() if value_199 is not None else None
                value_201 = _Cell(value_200)
                return value_192(value_194, value_196, value_198, value_201)
            return _Function(fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7, invoke, clone, state._function_code(fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7), (state, capture0, capture1, capture2, capture3,))
        value_202 = value_192(value_185, value_187, value_189, value_191)
        if value_179 is not None:
            raise value_179
        value_180._cell(7).value = value_202
        value_203 = local_t2p_l18_8601e4b9fd_149
        return value_203
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52 = False
def fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52"
    if not _by_value:
        local_t2p_l21_5df930dc86_0 = local_t2p_l21_5df930dc86_0._value if not local_t2p_l21_5df930dc86_0._state else local_t2p_l21_5df930dc86_0.get()
        local_t2p_l22_ac72df1520_1 = local_t2p_l22_ac72df1520_1._value if not local_t2p_l22_ac72df1520_1._state else local_t2p_l22_ac72df1520_1.get()
        local_t2p_l23_70c7383ef8_2 = local_t2p_l23_70c7383ef8_2._value if not local_t2p_l23_70c7383ef8_2._state else local_t2p_l23_70c7383ef8_2.get()
    global _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52, unit_978244ecfe9e, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_d2d8637e52 = True
    try:
        value_4 = local_t2p_l23_70c7383ef8_2
        if value_4 is None:
            raise PortableFault(1, None)
        value_5 = value_4._value if not value_4._state else value_4.get()
        if value_5:
            value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: dynamic stylesheet attachment requires its original load/lifecycle protocol", True)
        else:
            pass
        local_t2p_l24_80c640f929_6 = 0.0
        while True:
            value_8 = local_t2p_l24_80c640f929_6
            value_9 = local_t2p_l21_5df930dc86_0
            if value_9 is None:
                raise PortableFault(1, None)
            value_10 = value_9._value if not value_9._state else value_9.get()
            value_11 = len(value_10.cells)
            value_12 = int(value_11) & ((1 << 64) - 1)
            value_13 = float(value_12)
            value_14 = value_8 < value_13
            value_15 = value_14
            if not value_15:
                break
            try:
                value_16 = local_t2p_l21_5df930dc86_0
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16._value if not value_16._state else value_16.get()
                value_18 = local_t2p_l24_80c640f929_6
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
                value_21 = value_17.cells[value_20]
                value_21 = value_21._value if not value_21._state else value_21.get()
                local_t2p_l25_e68f9c066f_21 = value_21
                value_23 = local_t2p_l25_e68f9c066f_21
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                local_t2p_l26_3953cfda15_25 = value_25
                local_t2p_l27_bbe1d21ecf_26 = False
                while True:
                    value_28 = local_t2p_l26_3953cfda15_25
                    value_29 = value_28 >= 0.0
                    value_30 = value_29
                    if not value_30:
                        break
                    try:
                        value_31 = local_t2p_l26_3953cfda15_25
                        value_32 = value_31 == 0.0
                        if value_32:
                            local_t2p_l27_bbe1d21ecf_26 = True
                            raise _Break()
                        else:
                            pass
                        value_33 = local_t2p_l22_ac72df1520_1
                        value_34 = local_t2p_l26_3953cfda15_25
                        value_35 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_33, value_34, True)
                        if value_35 is None:
                            raise PortableFault(1, None)
                        value_36 = value_35._value if not value_35._state else value_35.get()
                        value_37 = (value_36._fields[5].get() if value_36._addressed & (1 << 5) else value_36._fields[5])
                        local_t2p_l26_3953cfda15_25 = value_37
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
                value_38 = local_t2p_l27_bbe1d21ecf_26
                value_39 = not (value_38)
                value_40 = value_39
                if not value_39:
                    value_41 = local_t2p_l22_ac72df1520_1
                    value_42 = local_t2p_l25_e68f9c066f_21
                    if value_42 is None:
                        raise PortableFault(1, None)
                    value_43 = value_42._value if not value_42._state else value_42.get()
                    value_44 = (value_43._fields[0].get() if value_43._addressed & (1 << 0) else value_43._fields[0])
                    value_45 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_41, value_44, "href", True)
                    value_46 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_45, True)
                    value_47 = local_t2p_l25_e68f9c066f_21
                    if value_47 is None:
                        raise PortableFault(1, None)
                    value_48 = value_47._value if not value_47._state else value_47.get()
                    value_49 = (value_48._fields[1].get() if value_48._addressed & (1 << 1) else value_48._fields[1])
                    value_50 = value_46 != value_49
                    value_40 = value_50
                value_51 = value_40
                if not value_40:
                    value_52 = local_t2p_l22_ac72df1520_1
                    value_53 = local_t2p_l25_e68f9c066f_21
                    if value_53 is None:
                        raise PortableFault(1, None)
                    value_54 = value_53._value if not value_53._state else value_53.get()
                    value_55 = (value_54._fields[0].get() if value_54._addressed & (1 << 0) else value_54._fields[0])
                    value_56 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_52, value_55, "rel", True)
                    value_57 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_56, True)
                    value_58 = local_t2p_l25_e68f9c066f_21
                    if value_58 is None:
                        raise PortableFault(1, None)
                    value_59 = value_58._value if not value_58._state else value_58.get()
                    value_60 = (value_59._fields[2].get() if value_59._addressed & (1 << 2) else value_59._fields[2])
                    value_61 = value_57 != value_60
                    value_51 = value_61
                value_62 = value_51
                if not value_51:
                    value_63 = local_t2p_l22_ac72df1520_1
                    value_64 = local_t2p_l25_e68f9c066f_21
                    if value_64 is None:
                        raise PortableFault(1, None)
                    value_65 = value_64._value if not value_64._state else value_64.get()
                    value_66 = (value_65._fields[0].get() if value_65._addressed & (1 << 0) else value_65._fields[0])
                    value_67 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_63, value_66, "media", True)
                    value_68 = fn_t2p_rt_browser_css_document_ts_text_503__834878fcec(state, value_67, True)
                    value_69 = local_t2p_l25_e68f9c066f_21
                    if value_69 is None:
                        raise PortableFault(1, None)
                    value_70 = value_69._value if not value_69._state else value_69.get()
                    value_71 = (value_70._fields[3].get() if value_70._addressed & (1 << 3) else value_70._fields[3])
                    value_72 = value_68 != value_71
                    value_62 = value_72
                value_73 = value_62
                if not value_62:
                    value_74 = local_t2p_l22_ac72df1520_1
                    value_75 = local_t2p_l25_e68f9c066f_21
                    if value_75 is None:
                        raise PortableFault(1, None)
                    value_76 = value_75._value if not value_75._state else value_75.get()
                    value_77 = (value_76._fields[0].get() if value_76._addressed & (1 << 0) else value_76._fields[0])
                    value_78 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomGetAttribute_a2e0ca72b8(state, value_74, value_77, "disabled", True)
                    value_79 = value_78.tag
                    value_80 = value_79 != 1
                    value_73 = value_80
                if value_73:
                    value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: dynamic stylesheet attachment requires its original load/lifecycle protocol", True)
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_82 = local_t2p_l24_80c640f929_6
                value_83 = value_82 + 1.0
                local_t2p_l24_80c640f929_6 = value_83
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

def fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, local_t2p_l32_adacdc6612_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_9758387e07"
    if not _by_value:
        local_t2p_l28_fa5f01525c_0 = local_t2p_l28_fa5f01525c_0._value if not local_t2p_l28_fa5f01525c_0._state else local_t2p_l28_fa5f01525c_0.get()
        local_t2p_l29_4c5d1997b2_1 = local_t2p_l29_4c5d1997b2_1._value if not local_t2p_l29_4c5d1997b2_1._state else local_t2p_l29_4c5d1997b2_1.get()
        local_t2p_l30_f4b3324412_2 = local_t2p_l30_f4b3324412_2._value if not local_t2p_l30_f4b3324412_2._state else local_t2p_l30_f4b3324412_2.get()
        local_t2p_l31_c45a39a612_3 = local_t2p_l31_c45a39a612_3._value if not local_t2p_l31_c45a39a612_3._state else local_t2p_l31_c45a39a612_3.get()
        local_t2p_l32_adacdc6612_4 = local_t2p_l32_adacdc6612_4._value if not local_t2p_l32_adacdc6612_4._state else local_t2p_l32_adacdc6612_4.get()
    try:
        value_6 = local_t2p_l30_f4b3324412_2
        value_7 = local_t2p_l31_c45a39a612_3
        value_8 = local_t2p_l32_adacdc6612_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_9 = value_6.invoke(value_7, value_8)
        local_t2p_l33_2273933e52_9 = 0.0
        while True:
            value_11 = local_t2p_l33_2273933e52_9
            value_12 = local_t2p_l28_fa5f01525c_0
            if value_12 is None:
                raise PortableFault(1, None)
            value_13 = value_12._value if not value_12._state else value_12.get()
            value_14 = len(value_13.cells)
            value_15 = int(value_14) & ((1 << 64) - 1)
            value_16 = float(value_15)
            value_17 = value_11 < value_16
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = local_t2p_l28_fa5f01525c_0
                if value_19 is None:
                    raise PortableFault(1, None)
                value_20 = value_19._value if not value_19._state else value_19.get()
                value_21 = local_t2p_l33_2273933e52_9
                value_22 = value_21
                if math.isnan(value_22):
                    value_22 = 0
                elif math.isinf(value_22):
                    value_22 = ((1 << 64) - 1) if value_22 > 0 else 0
                else:
                    value_22 = int(value_22)
                value_23 = int(value_22) & ((1 << 64) - 1)
                if value_23 < 0 or value_23 >= len(value_20.cells):
                    raise PortableFault(1, None)
                value_24 = value_20.cells[value_23]
                value_24 = value_24._value if not value_24._state else value_24.get()
                if value_24 is None:
                    raise PortableFault(1, None)
                value_25 = value_24._value if not value_24._state else value_24.get()
                value_26 = (value_25._fields[0].get() if value_25._addressed & (1 << 0) else value_25._fields[0])
                value_27 = local_t2p_l31_c45a39a612_3
                value_28 = value_26 == value_27
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l32_adacdc6612_4
                    value_31 = value_30 == "href"
                    value_32 = value_31
                    if not value_31:
                        value_33 = local_t2p_l32_adacdc6612_4
                        value_34 = value_33 == "rel"
                        value_32 = value_34
                    value_35 = value_32
                    if not value_32:
                        value_36 = local_t2p_l32_adacdc6612_4
                        value_37 = value_36 == "media"
                        value_35 = value_37
                    value_38 = value_35
                    if not value_35:
                        value_39 = local_t2p_l32_adacdc6612_4
                        value_40 = value_39 == "disabled"
                        value_38 = value_40
                    value_29 = value_38
                if value_29:
                    value_41 = local_t2p_l29_4c5d1997b2_1
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_41._value = True
                    value_41._state = 0
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_42 = local_t2p_l33_2273933e52_9
                value_43 = value_42 + 1.0
                local_t2p_l33_2273933e52_9 = value_43
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7 = False
def fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, local_t2p_l38_1ba6fabe56_4, _by_value=False) -> None:
    "Generated function: fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
        local_t2p_l36_817f2a98e4_2 = local_t2p_l36_817f2a98e4_2._value if not local_t2p_l36_817f2a98e4_2._state else local_t2p_l36_817f2a98e4_2.get()
        local_t2p_l37_91a9f6584d_3 = local_t2p_l37_91a9f6584d_3._value if not local_t2p_l37_91a9f6584d_3._state else local_t2p_l37_91a9f6584d_3.get()
        local_t2p_l38_1ba6fabe56_4 = local_t2p_l38_1ba6fabe56_4._value if not local_t2p_l38_1ba6fabe56_4._state else local_t2p_l38_1ba6fabe56_4.get()
    global _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7:
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_browser_css_document_ts_t2p_stati_a711b60ea7 = True
    try:
        value_6 = local_t2p_l37_91a9f6584d_3
        value_7 = local_t2p_l38_1ba6fabe56_4
        if value_6 is None:
            raise PortableFault(1, None)
        value_8 = value_6.invoke(value_7)
        local_t2p_l39_f5e4bdac94_8 = 0.0
        while True:
            value_10 = local_t2p_l39_f5e4bdac94_8
            value_11 = local_t2p_l34_ff37ecc8ca_0
            if value_11 is None:
                raise PortableFault(1, None)
            value_12 = value_11._value if not value_11._state else value_11.get()
            value_13 = len(value_12.cells)
            value_14 = int(value_13) & ((1 << 64) - 1)
            value_15 = float(value_14)
            value_16 = value_10 < value_15
            value_17 = value_16
            if not value_17:
                break
            try:
                value_18 = local_t2p_l34_ff37ecc8ca_0
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18._value if not value_18._state else value_18.get()
                value_20 = local_t2p_l39_f5e4bdac94_8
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
                value_23 = value_19.cells[value_22]
                value_23 = value_23._value if not value_23._state else value_23.get()
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23._value if not value_23._state else value_23.get()
                value_25 = (value_24._fields[0].get() if value_24._addressed & (1 << 0) else value_24._fields[0])
                local_t2p_l40_8779ef86a9_25 = value_25
                while True:
                    value_27 = local_t2p_l40_8779ef86a9_25
                    value_28 = value_27 >= 0.0
                    value_29 = value_28
                    if not value_29:
                        break
                    try:
                        value_30 = local_t2p_l40_8779ef86a9_25
                        value_31 = local_t2p_l38_1ba6fabe56_4
                        value_32 = value_30 == value_31
                        if value_32:
                            value_33 = local_t2p_l36_817f2a98e4_2
                            if value_33 is None:
                                raise PortableFault(1, None)
                            value_33._value = True
                            value_33._state = 0
                            raise _Break()
                        else:
                            pass
                        value_34 = local_t2p_l35_b2aa569bbd_1
                        value_35 = local_t2p_l40_8779ef86a9_25
                        value_36 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_3168____bb1eee90e3(state, value_34, value_35, True)
                        if value_36 is None:
                            raise PortableFault(1, None)
                        value_37 = value_36._value if not value_36._state else value_36.get()
                        value_38 = (value_37._fields[5].get() if value_37._addressed & (1 << 5) else value_37._fields[5])
                        local_t2p_l40_8779ef86a9_25 = value_38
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
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_39 = local_t2p_l39_f5e4bdac94_8
                value_40 = value_39 + 1.0
                local_t2p_l39_f5e4bdac94_8 = value_40
            except _Continue:
                continue
            except _Break:
                break
        return None
    except _Return as returned:
        return returned.value
