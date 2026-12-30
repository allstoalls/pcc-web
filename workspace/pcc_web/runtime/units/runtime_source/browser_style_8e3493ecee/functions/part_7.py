# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
_linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491 = False
def fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491(state, local_t2p_l55_88de113ff7_0, local_t2p_l56_3eec12e389_1, _by_value=False) -> str:
    "Generated function: fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491"
    if not _by_value:
        local_t2p_l55_88de113ff7_0 = local_t2p_l55_88de113ff7_0._value if not local_t2p_l55_88de113ff7_0._state else local_t2p_l55_88de113ff7_0.get()
        local_t2p_l56_3eec12e389_1 = local_t2p_l56_3eec12e389_1._value if not local_t2p_l56_3eec12e389_1._state else local_t2p_l56_3eec12e389_1.get()
    global _linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491, unit_42e4f92d4c43, unit_71732140551d, unit_978244ecfe9e, unit_bac604d1f20d, unit_eb89fb697373
    if not _linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_2 as unit_42e4f92d4c43
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_e as unit_71732140551d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_8 as unit_bac604d1f20d
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_browser_style_ts_normalized_5169__402cfce491 = True
    try:
        value_3 = local_t2p_l55_88de113ff7_0
        value_4 = value_3 == "order"
        if value_4:
            value_5 = local_t2p_l56_3eec12e389_1
            value_6 = unit_bac604d1f20d.fn_t2p_rt_browser_style_ts_integerValue_425_7d8d03c8d3(state, value_5, False, True)
            return value_6
        else:
            pass
        value_7 = local_t2p_l55_88de113ff7_0
        value_8 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_7, True)
        value_9 = value_8
        if value_8:
            value_10 = local_t2p_l56_3eec12e389_1
            value_11 = unit_71732140551d.fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673(state, value_10, True)
            value_9 = value_11
        if value_9:
            value_12 = local_t2p_l56_3eec12e389_1
            return value_12
        else:
            pass
        value_13 = local_t2p_l56_3eec12e389_1
        value_14 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_13, True)
        local_t2p_l57_b6d032597d_14 = value_14
        value_16 = local_t2p_l55_88de113ff7_0
        value_17 = value_16 == "visibility"
        if value_17:
            value_18 = local_t2p_l57_b6d032597d_14
            value_19 = value_18 == "visible"
            value_20 = value_19
            if not value_19:
                value_21 = local_t2p_l57_b6d032597d_14
                value_22 = value_21 == "hidden"
                value_20 = value_22
            value_23 = value_20
            if not value_20:
                value_24 = local_t2p_l57_b6d032597d_14
                value_25 = value_24 == "collapse"
                value_23 = value_25
            value_26 = value_23
            if not value_23:
                value_27 = local_t2p_l57_b6d032597d_14
                value_28 = value_27 == "inherit"
                value_26 = value_28
            value_29 = value_26
            if not value_26:
                value_30 = local_t2p_l57_b6d032597d_14
                value_31 = value_30 == "initial"
                value_29 = value_31
            value_32 = value_29
            if not value_29:
                value_33 = local_t2p_l57_b6d032597d_14
                value_34 = value_33 == "unset"
                value_32 = value_34
            if value_32:
                value_36 = local_t2p_l57_b6d032597d_14
                value_35 = value_36
            else:
                value_35 = ""
            return value_35
        else:
            pass
        value_37 = local_t2p_l55_88de113ff7_0
        value_38 = value_37 == "user-select"
        if value_38:
            value_39 = local_t2p_l57_b6d032597d_14
            value_40 = value_39 == "auto"
            value_41 = value_40
            if not value_40:
                value_42 = local_t2p_l57_b6d032597d_14
                value_43 = value_42 == "none"
                value_41 = value_43
            value_44 = value_41
            if not value_41:
                value_45 = local_t2p_l57_b6d032597d_14
                value_46 = value_45 == "text"
                value_44 = value_46
            value_47 = value_44
            if not value_44:
                value_48 = local_t2p_l57_b6d032597d_14
                value_49 = value_48 == "all"
                value_47 = value_49
            if value_47:
                value_51 = local_t2p_l57_b6d032597d_14
                value_50 = value_51
            else:
                value_50 = ""
            return value_50
        else:
            pass
        value_52 = local_t2p_l55_88de113ff7_0
        value_53 = value_52 == "white-space"
        if value_53:
            value_54 = local_t2p_l57_b6d032597d_14
            value_55 = value_54 == "normal"
            value_56 = value_55
            if not value_55:
                value_57 = local_t2p_l57_b6d032597d_14
                value_58 = value_57 == "pre"
                value_56 = value_58
            value_59 = value_56
            if not value_56:
                value_60 = local_t2p_l57_b6d032597d_14
                value_61 = value_60 == "pre-wrap"
                value_59 = value_61
            value_62 = value_59
            if not value_59:
                value_63 = local_t2p_l57_b6d032597d_14
                value_64 = value_63 == "pre-line"
                value_62 = value_64
            value_65 = value_62
            if not value_62:
                value_66 = local_t2p_l57_b6d032597d_14
                value_67 = value_66 == "nowrap"
                value_65 = value_67
            value_68 = value_65
            if not value_65:
                value_69 = local_t2p_l57_b6d032597d_14
                value_70 = value_69 == "break-spaces"
                value_68 = value_70
            if value_68:
                value_72 = local_t2p_l57_b6d032597d_14
                value_71 = value_72
            else:
                value_71 = ""
            return value_71
        else:
            pass
        value_73 = local_t2p_l55_88de113ff7_0
        value_74 = value_73 == "word-break"
        if value_74:
            value_75 = local_t2p_l57_b6d032597d_14
            value_76 = value_75 == "normal"
            value_77 = value_76
            if not value_76:
                value_78 = local_t2p_l57_b6d032597d_14
                value_79 = value_78 == "break-all"
                value_77 = value_79
            value_80 = value_77
            if not value_77:
                value_81 = local_t2p_l57_b6d032597d_14
                value_82 = value_81 == "keep-all"
                value_80 = value_82
            value_83 = value_80
            if not value_80:
                value_84 = local_t2p_l57_b6d032597d_14
                value_85 = value_84 == "break-word"
                value_83 = value_85
            if value_83:
                value_87 = local_t2p_l57_b6d032597d_14
                value_86 = value_87
            else:
                value_86 = ""
            return value_86
        else:
            pass
        value_88 = local_t2p_l55_88de113ff7_0
        value_89 = value_88 == "scroll-behavior"
        if value_89:
            value_90 = local_t2p_l57_b6d032597d_14
            value_91 = value_90 == "auto"
            value_92 = value_91
            if not value_91:
                value_93 = local_t2p_l57_b6d032597d_14
                value_94 = value_93 == "smooth"
                value_92 = value_94
            if value_92:
                value_96 = local_t2p_l57_b6d032597d_14
                value_95 = value_96
            else:
                value_95 = ""
            return value_95
        else:
            pass
        value_97 = local_t2p_l55_88de113ff7_0
        value_98 = value_97 == "overflow-anchor"
        if value_98:
            value_99 = local_t2p_l57_b6d032597d_14
            value_100 = value_99 == "auto"
            value_101 = value_100
            if not value_100:
                value_102 = local_t2p_l57_b6d032597d_14
                value_103 = value_102 == "none"
                value_101 = value_103
            if value_101:
                value_105 = local_t2p_l57_b6d032597d_14
                value_104 = value_105
            else:
                value_104 = ""
            return value_104
        else:
            pass
        value_106 = local_t2p_l55_88de113ff7_0
        value_107 = value_106 == "color-scheme"
        value_108 = value_107
        if value_107:
            value_109 = local_t2p_l57_b6d032597d_14
            value_110 = value_109 == "dark"
            value_111 = value_110
            if not value_110:
                value_112 = local_t2p_l57_b6d032597d_14
                value_113 = value_112 == "light"
                value_111 = value_113
            value_114 = value_111
            if not value_111:
                value_115 = local_t2p_l57_b6d032597d_14
                value_116 = value_115 == "normal"
                value_114 = value_116
            value_117 = value_114
            if not value_114:
                value_118 = local_t2p_l57_b6d032597d_14
                value_119 = value_118 == "light dark"
                value_117 = value_119
            value_120 = value_117
            if not value_117:
                value_121 = local_t2p_l57_b6d032597d_14
                value_122 = value_121 == "dark light"
                value_120 = value_122
            value_108 = value_120
        if value_108:
            value_123 = local_t2p_l57_b6d032597d_14
            return value_123
        else:
            pass
        value_124 = local_t2p_l55_88de113ff7_0
        value_125 = value_124 == "position"
        value_126 = value_125
        if value_125:
            value_127 = local_t2p_l57_b6d032597d_14
            value_128 = value_127 == "absolute"
            value_129 = value_128
            if not value_128:
                value_130 = local_t2p_l57_b6d032597d_14
                value_131 = value_130 == "relative"
                value_129 = value_131
            value_132 = value_129
            if not value_129:
                value_133 = local_t2p_l57_b6d032597d_14
                value_134 = value_133 == "fixed"
                value_132 = value_134
            value_135 = value_132
            if not value_132:
                value_136 = local_t2p_l57_b6d032597d_14
                value_137 = value_136 == "sticky"
                value_135 = value_137
            value_138 = value_135
            if not value_135:
                value_139 = local_t2p_l57_b6d032597d_14
                value_140 = value_139 == "static"
                value_138 = value_140
            value_126 = value_138
        if value_126:
            value_141 = local_t2p_l57_b6d032597d_14
            return value_141
        else:
            pass
        value_142 = local_t2p_l55_88de113ff7_0
        value_143 = value_142 == "overflow"
        value_144 = value_143
        if not value_143:
            value_145 = local_t2p_l55_88de113ff7_0
            value_146 = value_145 == "overflow-x"
            value_144 = value_146
        value_147 = value_144
        if not value_144:
            value_148 = local_t2p_l55_88de113ff7_0
            value_149 = value_148 == "overflow-y"
            value_147 = value_149
        if value_147:
            value_150 = local_t2p_l57_b6d032597d_14
            value_151 = value_150 == "hidden"
            value_152 = value_151
            if not value_151:
                value_153 = local_t2p_l57_b6d032597d_14
                value_154 = value_153 == "visible"
                value_152 = value_154
            value_155 = value_152
            if not value_152:
                value_156 = local_t2p_l57_b6d032597d_14
                value_157 = value_156 == "clip"
                value_155 = value_157
            value_158 = value_155
            if not value_155:
                value_159 = local_t2p_l57_b6d032597d_14
                value_160 = value_159 == "auto"
                value_158 = value_160
            value_161 = value_158
            if not value_158:
                value_162 = local_t2p_l57_b6d032597d_14
                value_163 = value_162 == "scroll"
                value_161 = value_163
            if value_161:
                value_164 = local_t2p_l57_b6d032597d_14
                return value_164
            else:
                pass
        else:
            pass
        value_165 = local_t2p_l55_88de113ff7_0
        value_166 = value_165 == "display"
        value_167 = value_166
        if value_166:
            value_168 = local_t2p_l57_b6d032597d_14
            value_169 = value_168 == "none"
            value_170 = value_169
            if not value_169:
                value_171 = local_t2p_l57_b6d032597d_14
                value_172 = value_171 == "contents"
                value_170 = value_172
            value_173 = value_170
            if not value_170:
                value_174 = local_t2p_l57_b6d032597d_14
                value_175 = value_174 == "block"
                value_173 = value_175
            value_176 = value_173
            if not value_173:
                value_177 = local_t2p_l57_b6d032597d_14
                value_178 = value_177 == "inline"
                value_176 = value_178
            value_179 = value_176
            if not value_176:
                value_180 = local_t2p_l57_b6d032597d_14
                value_181 = value_180 == "inline-block"
                value_179 = value_181
            value_182 = value_179
            if not value_179:
                value_183 = local_t2p_l57_b6d032597d_14
                value_184 = value_183 == "flex"
                value_182 = value_184
            value_185 = value_182
            if not value_182:
                value_186 = local_t2p_l57_b6d032597d_14
                value_187 = value_186 == "inline-flex"
                value_185 = value_187
            value_188 = value_185
            if not value_185:
                value_189 = local_t2p_l57_b6d032597d_14
                value_190 = value_189 == "grid"
                value_188 = value_190
            value_191 = value_188
            if not value_188:
                value_192 = local_t2p_l57_b6d032597d_14
                value_193 = value_192 == "inline-grid"
                value_191 = value_193
            value_167 = value_191
        if value_167:
            value_194 = local_t2p_l57_b6d032597d_14
            return value_194
        else:
            pass
        value_195 = local_t2p_l55_88de113ff7_0
        value_196 = value_195 == "anchor-name"
        value_197 = value_196
        if not value_196:
            value_198 = local_t2p_l55_88de113ff7_0
            value_199 = value_198 == "position-anchor"
            value_197 = value_199
        value_200 = value_197
        if value_197:
            value_201 = local_t2p_l56_3eec12e389_1
            value_202 = unit_42e4f92d4c43.fn_t2p_rt_browser_style_ts_customName_10765_a09dddafd9(state, value_201, True)
            value_203 = value_202
            if not value_202:
                value_204 = local_t2p_l57_b6d032597d_14
                value_205 = value_204 == "none"
                value_203 = value_205
            value_206 = value_203
            if not value_203:
                value_207 = local_t2p_l57_b6d032597d_14
                value_208 = value_207 == "auto"
                value_206 = value_208
            value_200 = value_206
        if value_200:
            value_209 = local_t2p_l56_3eec12e389_1
            return value_209
        else:
            pass
        value_210 = local_t2p_l55_88de113ff7_0
        value_211 = value_210 == "grid-template-columns"
        value_212 = value_211
        if not value_211:
            value_213 = local_t2p_l55_88de113ff7_0
            value_214 = value_213 == "grid-template-rows"
            value_212 = value_214
        value_215 = value_212
        if value_212:
            value_216 = local_t2p_l56_3eec12e389_1
            value_217 = unit_71732140551d.fn_t2p_rt_browser_style_ts_compoundValue_11_10f0dc5673(state, value_216, True)
            value_215 = value_217
        if value_215:
            value_218 = local_t2p_l56_3eec12e389_1
            return value_218
        else:
            pass
        value_219 = local_t2p_l55_88de113ff7_0
        value_220 = value_219 == "width"
        value_221 = value_220
        if not value_220:
            value_222 = local_t2p_l55_88de113ff7_0
            value_223 = value_222 == "height"
            value_221 = value_223
        value_224 = value_221
        if not value_221:
            value_225 = local_t2p_l55_88de113ff7_0
            value_226 = value_225 == "min-width"
            value_224 = value_226
        value_227 = value_224
        if not value_224:
            value_228 = local_t2p_l55_88de113ff7_0
            value_229 = value_228 == "min-height"
            value_227 = value_229
        value_230 = value_227
        if not value_227:
            value_231 = local_t2p_l55_88de113ff7_0
            value_232 = value_231 == "max-width"
            value_230 = value_232
        value_233 = value_230
        if not value_230:
            value_234 = local_t2p_l55_88de113ff7_0
            value_235 = value_234 == "max-height"
            value_233 = value_235
        value_236 = value_233
        if not value_233:
            value_237 = local_t2p_l55_88de113ff7_0
            value_238 = value_237 == "top"
            value_236 = value_238
        value_239 = value_236
        if not value_236:
            value_240 = local_t2p_l55_88de113ff7_0
            value_241 = value_240 == "bottom"
            value_239 = value_241
        value_242 = value_239
        if not value_239:
            value_243 = local_t2p_l55_88de113ff7_0
            value_244 = value_243 == "right"
            value_242 = value_244
        value_245 = value_242
        if not value_242:
            value_246 = local_t2p_l55_88de113ff7_0
            value_247 = value_246 == "left"
            value_245 = value_247
        if value_245:
            value_248 = local_t2p_l57_b6d032597d_14
            value_249 = value_248 == "0"
            if value_249:
                return "0px"
            else:
                pass
            value_250 = local_t2p_l57_b6d032597d_14
            value_251 = value_250 == "auto"
            if value_251:
                value_252 = local_t2p_l57_b6d032597d_14
                return value_252
            else:
                pass
            value_253 = local_t2p_l57_b6d032597d_14
            value_254 = value_253.encode('utf-16-le')
            def value_255(raw):
                return _Vector([_Cell(float((raw[i] | (raw[i + 1] << 8)))) for i in range(0, len(raw), 2)], len(raw) // 2)
            value_256 = value_255(value_254)
            local_t2p_l58_6c79e4146d_256 = _Cell(value_256)
            value_258 = local_t2p_l58_6c79e4146d_256
            value_259 = value_258
            local_t2p_l59_1390630493_259 = value_259
            value_261 = local_t2p_l59_1390630493_259
            if value_261 is None:
                raise PortableFault(1, None)
            value_262 = value_261._value if not value_261._state else value_261.get()
            value_263 = len(value_262.cells)
            value_264 = int(value_263) & ((1 << 64) - 1)
            value_265 = float(value_264)
            value_266 = value_265 > 0.0
            value_267 = value_266
            if value_266:
                value_268 = local_t2p_l59_1390630493_259
                if value_268 is None:
                    raise PortableFault(1, None)
                value_269 = value_268._value if not value_268._state else value_268.get()
                value_270 = 0.0
                if math.isnan(value_270):
                    value_270 = 0
                elif math.isinf(value_270):
                    value_270 = ((1 << 64) - 1) if value_270 > 0 else 0
                else:
                    value_270 = int(value_270)
                value_271 = int(value_270) & ((1 << 64) - 1)
                if value_271 < 0 or value_271 >= len(value_269.cells):
                    raise PortableFault(1, None)
                value_272 = value_269.cells[value_271]
                value_272 = value_272._value if not value_272._state else value_272.get()
                value_273 = value_272 == 45.0
                value_267 = value_273
            if value_267:
                value_274 = 1.0
            else:
                value_274 = 0.0
            local_t2p_l60_9f8a8b22eb_274 = value_274
            value_276 = local_t2p_l60_9f8a8b22eb_274
            local_t2p_l61_2f58a2b6a6_276 = value_276
            while True:
                value_278 = local_t2p_l60_9f8a8b22eb_274
                value_279 = local_t2p_l59_1390630493_259
                if value_279 is None:
                    raise PortableFault(1, None)
                value_280 = value_279._value if not value_279._state else value_279.get()
                value_281 = len(value_280.cells)
                value_282 = int(value_281) & ((1 << 64) - 1)
                value_283 = float(value_282)
                value_284 = value_278 < value_283
                value_285 = value_284
                if value_284:
                    value_286 = local_t2p_l59_1390630493_259
                    if value_286 is None:
                        raise PortableFault(1, None)
                    value_287 = value_286._value if not value_286._state else value_286.get()
                    value_288 = local_t2p_l60_9f8a8b22eb_274
                    value_289 = value_288
                    if math.isnan(value_289):
                        value_289 = 0
                    elif math.isinf(value_289):
                        value_289 = ((1 << 64) - 1) if value_289 > 0 else 0
                    else:
                        value_289 = int(value_289)
                    value_290 = int(value_289) & ((1 << 64) - 1)
                    if value_290 < 0 or value_290 >= len(value_287.cells):
                        raise PortableFault(1, None)
                    value_291 = value_287.cells[value_290]
                    value_291 = value_291._value if not value_291._state else value_291.get()
                    value_292 = value_291 >= 48.0
                    value_285 = value_292
                value_293 = value_285
                if value_285:
                    value_294 = local_t2p_l59_1390630493_259
                    if value_294 is None:
                        raise PortableFault(1, None)
                    value_295 = value_294._value if not value_294._state else value_294.get()
                    value_296 = local_t2p_l60_9f8a8b22eb_274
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
                    value_299 = value_295.cells[value_298]
                    value_299 = value_299._value if not value_299._state else value_299.get()
                    value_300 = value_299 <= 57.0
                    value_293 = value_300
                value_301 = value_293
                if not value_301:
                    break
                try:
                    value_302 = local_t2p_l60_9f8a8b22eb_274
                    value_303 = value_302 + 1.0
                    local_t2p_l60_9f8a8b22eb_274 = value_303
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
            value_304 = local_t2p_l60_9f8a8b22eb_274
            value_305 = local_t2p_l59_1390630493_259
            if value_305 is None:
                raise PortableFault(1, None)
            value_306 = value_305._value if not value_305._state else value_305.get()
            value_307 = len(value_306.cells)
            value_308 = int(value_307) & ((1 << 64) - 1)
            value_309 = float(value_308)
            value_310 = value_304 < value_309
            value_311 = value_310
            if value_310:
                value_312 = local_t2p_l59_1390630493_259
                if value_312 is None:
                    raise PortableFault(1, None)
                value_313 = value_312._value if not value_312._state else value_312.get()
                value_314 = local_t2p_l60_9f8a8b22eb_274
                value_315 = value_314
                if math.isnan(value_315):
                    value_315 = 0
                elif math.isinf(value_315):
                    value_315 = ((1 << 64) - 1) if value_315 > 0 else 0
                else:
                    value_315 = int(value_315)
                value_316 = int(value_315) & ((1 << 64) - 1)
                if value_316 < 0 or value_316 >= len(value_313.cells):
                    raise PortableFault(1, None)
                value_317 = value_313.cells[value_316]
                value_317 = value_317._value if not value_317._state else value_317.get()
                value_318 = value_317 == 46.0
                value_311 = value_318
            if value_311:
                value_319 = local_t2p_l60_9f8a8b22eb_274
                value_320 = value_319 + 1.0
                local_t2p_l60_9f8a8b22eb_274 = value_320
                while True:
                    value_321 = local_t2p_l60_9f8a8b22eb_274
                    value_322 = local_t2p_l59_1390630493_259
                    if value_322 is None:
                        raise PortableFault(1, None)
                    value_323 = value_322._value if not value_322._state else value_322.get()
                    value_324 = len(value_323.cells)
                    value_325 = int(value_324) & ((1 << 64) - 1)
                    value_326 = float(value_325)
                    value_327 = value_321 < value_326
                    value_328 = value_327
                    if value_327:
                        value_329 = local_t2p_l59_1390630493_259
                        if value_329 is None:
                            raise PortableFault(1, None)
                        value_330 = value_329._value if not value_329._state else value_329.get()
                        value_331 = local_t2p_l60_9f8a8b22eb_274
                        value_332 = value_331
                        if math.isnan(value_332):
                            value_332 = 0
                        elif math.isinf(value_332):
                            value_332 = ((1 << 64) - 1) if value_332 > 0 else 0
                        else:
                            value_332 = int(value_332)
                        value_333 = int(value_332) & ((1 << 64) - 1)
                        if value_333 < 0 or value_333 >= len(value_330.cells):
                            raise PortableFault(1, None)
                        value_334 = value_330.cells[value_333]
                        value_334 = value_334._value if not value_334._state else value_334.get()
                        value_335 = value_334 >= 48.0
                        value_328 = value_335
                    value_336 = value_328
                    if value_328:
                        value_337 = local_t2p_l59_1390630493_259
                        if value_337 is None:
                            raise PortableFault(1, None)
                        value_338 = value_337._value if not value_337._state else value_337.get()
                        value_339 = local_t2p_l60_9f8a8b22eb_274
                        value_340 = value_339
                        if math.isnan(value_340):
                            value_340 = 0
                        elif math.isinf(value_340):
                            value_340 = ((1 << 64) - 1) if value_340 > 0 else 0
                        else:
                            value_340 = int(value_340)
                        value_341 = int(value_340) & ((1 << 64) - 1)
                        if value_341 < 0 or value_341 >= len(value_338.cells):
                            raise PortableFault(1, None)
                        value_342 = value_338.cells[value_341]
                        value_342 = value_342._value if not value_342._state else value_342.get()
                        value_343 = value_342 <= 57.0
                        value_336 = value_343
                    value_344 = value_336
                    if not value_344:
                        break
                    try:
                        value_345 = local_t2p_l60_9f8a8b22eb_274
                        value_346 = value_345 + 1.0
                        local_t2p_l60_9f8a8b22eb_274 = value_346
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
            else:
                pass
            value_347 = local_t2p_l60_9f8a8b22eb_274
            value_348 = local_t2p_l61_2f58a2b6a6_276
            value_349 = value_347 > value_348
            value_350 = value_349
            if value_349:
                value_351 = local_t2p_l59_1390630493_259
                if value_351 is None:
                    raise PortableFault(1, None)
                value_352 = value_351._value if not value_351._state else value_351.get()
                value_353 = local_t2p_l60_9f8a8b22eb_274
                value_354 = value_353 - 1.0
                value_355 = value_354
                if math.isnan(value_355):
                    value_355 = 0
                elif math.isinf(value_355):
                    value_355 = ((1 << 64) - 1) if value_355 > 0 else 0
                else:
                    value_355 = int(value_355)
                value_356 = int(value_355) & ((1 << 64) - 1)
                if value_356 < 0 or value_356 >= len(value_352.cells):
                    raise PortableFault(1, None)
                value_357 = value_352.cells[value_356]
                value_357 = value_357._value if not value_357._state else value_357.get()
                value_358 = value_357 != 46.0
                value_350 = value_358
            if value_350:
                value_359 = local_t2p_l59_1390630493_259
                if value_359 is None:
                    raise PortableFault(1, None)
                value_360 = value_359._value if not value_359._state else value_359.get()
                value_361 = local_t2p_l60_9f8a8b22eb_274
                value_362 = value_361
                if math.isnan(value_362):
                    value_362 = 0
                elif math.isinf(value_362):
                    value_362 = ((1 << 64) - 1) if value_362 > 0 else 0
                else:
                    value_362 = int(value_362)
                value_363 = int(value_362) & ((1 << 64) - 1)
                value_364 = local_t2p_l59_1390630493_259
                if value_364 is None:
                    raise PortableFault(1, None)
                value_365 = value_364._value if not value_364._state else value_364.get()
                value_366 = len(value_365.cells)
                value_367 = int(value_366) & ((1 << 64) - 1)
                value_368 = float(value_367)
                value_369 = value_368
                if math.isnan(value_369):
                    value_369 = 0
                elif math.isinf(value_369):
                    value_369 = ((1 << 64) - 1) if value_369 > 0 else 0
                else:
                    value_369 = int(value_369)
                value_370 = int(value_369) & ((1 << 64) - 1)
                if value_363 < 0 or value_370 < value_363 or value_370 > len(value_360.cells):
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                value_371 = bytearray()
                for value_372 in range(value_363, value_370):
                    value_373 = value_360.cells[value_372]
                    value_373 = value_373._value if not value_373._state else value_373.get()
                    if not (0 <= value_373 <= 65535) or int(value_373) != value_373:
                        raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                    value_374 = int(value_373)
                    value_371.append(value_374 & 255)
                    value_371.append(value_374 >> 8)
                try:
                    value_375 = value_371.decode('utf-16-le')
                except UnicodeDecodeError:
                    raise PortableFault(1, "t2p: a string holding an unpaired surrogate (a pair cut in two) is not representable")
                local_t2p_l62_b3013a9588_375 = value_375
                value_377 = local_t2p_l62_b3013a9588_375
                value_378 = value_377 == "px"
                value_379 = value_378
                if not value_378:
                    value_380 = local_t2p_l62_b3013a9588_375
                    value_381 = value_380 == "%"
                    value_379 = value_381
                if value_379:
                    value_382 = local_t2p_l57_b6d032597d_14
                    return value_382
                else:
                    pass
            else:
                pass
        else:
            pass
        value_383 = local_t2p_l55_88de113ff7_0
        value_384 = "t2p: nonempty inline CSS declaration mutation needs its parser and activation owner: " + value_383
        value_385 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, value_384, True)
        return ""
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a = False
def fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a(state) -> None:
    "Generated function: fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a"
    global _linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_browser_style_ts_mutation_15226___451bedfa4a = True
    try:
        value_1 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFault_115496____86eb0d2abe(state, "t2p: inline CSS declaration mutation needs its parser and activation owner", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6 = False
def fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, _by_value=False):
    "Generated function: fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6"
    if not _by_value:
        local_t2p_l522_60f1e343f3_0 = local_t2p_l522_60f1e343f3_0._value if not local_t2p_l522_60f1e343f3_0._state else local_t2p_l522_60f1e343f3_0.get()
        local_t2p_l523_dc52ff6926_1 = local_t2p_l523_dc52ff6926_1._value if not local_t2p_l523_dc52ff6926_1._state else local_t2p_l523_dc52ff6926_1.get()
        local_t2p_l524_fe15ee999e_2 = local_t2p_l524_fe15ee999e_2._value if not local_t2p_l524_fe15ee999e_2._state else local_t2p_l524_fe15ee999e_2.get()
    global _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6, unit_6246d272c105
    if not _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6:
        from pcc_web.runtime.units.runtime_source.browser_style_8e3493ecee.functions import part_b as unit_6246d272c105
        _linked_fn_t2p_rt_browser_style_ts_t2p_static_fn_18_ef0499f2b6 = True
    try:
        value_4 = local_t2p_l522_60f1e343f3_0
        value_5 = local_t2p_l523_dc52ff6926_1
        value_6 = unit_6246d272c105.fn_t2p_rt_browser_style_ts_declarations_917_65dd9809b3(state, value_4, value_5, True)
        local_t2p_l525_a3d70e171d_6 = value_6
        value_8 = local_t2p_l524_fe15ee999e_2
        if value_8:
            value_10 = local_t2p_l522_60f1e343f3_0
            if value_10 is None:
                raise PortableFault(1, None)
            value_11 = value_10._value if not value_10._state else value_10.get()
            value_12 = (value_11._fields[2].get() if value_11._addressed & (1 << 2) else value_11._fields[2])
            value_9 = value_12
        else:
            value_13 = local_t2p_l522_60f1e343f3_0
            if value_13 is None:
                raise PortableFault(1, None)
            value_14 = value_13._value if not value_13._state else value_13.get()
            value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
            value_9 = value_15
        local_t2p_l526_573d1a5220_15 = value_9
        value_17 = _Vector([], 0)
        local_t2p_l527_e0c5459c24_17 = _Cell(value_17)
        value_19 = local_t2p_l527_e0c5459c24_17
        value_20 = value_19
        local_t2p_l528_c499f3437c_20 = value_20
        local_t2p_l529_e1ecbfe862_21 = 0.0
        while True:
            value_23 = local_t2p_l529_e1ecbfe862_21
            value_24 = local_t2p_l525_a3d70e171d_6
            if value_24 is None:
                raise PortableFault(1, None)
            value_25 = value_24._value if not value_24._state else value_24.get()
            value_26 = len(value_25.cells)
            value_27 = int(value_26) & ((1 << 64) - 1)
            value_28 = float(value_27)
            value_29 = value_23 < value_28
            value_30 = value_29
            if not value_30:
                break
            try:
                value_31 = local_t2p_l528_c499f3437c_20
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31._value if not value_31._state else value_31.get()
                value_33 = local_t2p_l529_e1ecbfe862_21
                local_t2p_l530_ba9203539e_33 = value_33
                value_35 = local_t2p_l530_ba9203539e_33
                value_36 = value_35 == 0.0
                if value_36:
                    value_37 = "0"
                else:
                    value_38 = local_t2p_l530_ba9203539e_33
                    value_39 = _t2p_float_text(value_38, 64, "Decimal")
                    value_37 = value_39
                value_40 = value_37
                value_41 = "" + value_40
                value_42 = value_32.capacity
                try:
                    value_32.cells.append(_Cell(value_41))
                    value_43 = len(value_32.cells)
                    value_32.capacity = value_42 if value_43 <= value_42 else max(value_43, max(1, value_42 * 2))
                    if value_32.capacity != value_42:
                        value_32.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_44 = local_t2p_l529_e1ecbfe862_21
                value_45 = value_44 + 1.0
                local_t2p_l529_e1ecbfe862_21 = value_45
            except _Continue:
                continue
            except _Break:
                break
        local_t2p_l531_fc838e851f_45 = 0.0
        while True:
            value_47 = local_t2p_l531_fc838e851f_45
            value_48 = local_t2p_l526_573d1a5220_15
            if value_48 is None:
                raise PortableFault(1, None)
            value_49 = value_48._value if not value_48._state else value_48.get()
            value_50 = len(value_49.cells)
            value_51 = int(value_50) & ((1 << 64) - 1)
            value_52 = float(value_51)
            value_53 = value_47 < value_52
            value_54 = value_53
            if not value_54:
                break
            try:
                value_55 = local_t2p_l528_c499f3437c_20
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55._value if not value_55._state else value_55.get()
                value_57 = local_t2p_l526_573d1a5220_15
                if value_57 is None:
                    raise PortableFault(1, None)
                value_58 = value_57._value if not value_57._state else value_57.get()
                value_59 = local_t2p_l531_fc838e851f_45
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
                value_62 = value_58.cells[value_61]
                value_62 = value_62._value if not value_62._state else value_62.get()
                value_63 = value_56.capacity
                try:
                    value_56.cells.append(_Cell(value_62))
                    value_64 = len(value_56.cells)
                    value_56.capacity = value_63 if value_64 <= value_63 else max(value_64, max(1, value_63 * 2))
                    if value_56.capacity != value_63:
                        value_56.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_65 = local_t2p_l531_fc838e851f_45
                value_66 = value_65 + 1.0
                local_t2p_l531_fc838e851f_45 = value_66
            except _Continue:
                continue
            except _Break:
                break
        value_67 = local_t2p_l528_c499f3437c_20
        return value_67
        raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
        return None
    except _Return as returned:
        return returned.value
