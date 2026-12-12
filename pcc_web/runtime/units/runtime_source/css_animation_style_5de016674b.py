# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_css_animation_style_ts_CssAnimati_994dd181ed(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636333733373335663631366536393664363137343639366636653566373337343739366336353566373437335f733433373337333431366536393664363137343639366636653533363536633635363337343639366636653566333433333339"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_spec_d4f02eaafd(self):
        return self._cell(0)

    @property
    def _slot_keyframe_d4b9bf321d(self):
        return self._cell(1)

    @property
    def _slot_position_5a45245950(self):
        return self._cell(2)

_linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f = False
def fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, local_t2p_l4968_ba26ea756f_0, local_t2p_l4969_2122209352_1, local_t2p_l4970_786444dcdf_2, local_t2p_l4971_656114e1e7_3, local_t2p_l4972_9678b4c25b_4, local_t2p_l4973_5ac391e602_5):
    "Generated function: fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f"
    global _linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f, unit_2a43c07b2c6b, unit_73e301235121, unit_79b938eedb28, unit_bc6bfd611a40
    if not _linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f:
        from pcc_web.runtime.units.runtime_source import css_animation_values_05f1d5d21f as unit_2a43c07b2c6b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        _linked_fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f = True
    with state._heap.frame(state, (local_t2p_l4968_ba26ea756f_0, local_t2p_l4969_2122209352_1, local_t2p_l4970_786444dcdf_2, local_t2p_l4971_656114e1e7_3, local_t2p_l4972_9678b4c25b_4, local_t2p_l4973_5ac391e602_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l4973_5ac391e602_5.get()
                value_8 = value_7 > 128.0
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = _Cell("t2p: inherited animation property exceeds its source depth profile")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_9)
                        _roots.operands[-1].append(value_10)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_11 = unit_2a43c07b2c6b.fn_t2p_rt_css_animation_values_ts_cssAnimat_0bfe9de917(state)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _roots.keep(_Vector([value_12], 1))
                        local_t2p_l4974_010eda32a1_13 = _roots.bind(_Cell(value_13))
                    value_15 = _roots.keep(local_t2p_l4974_010eda32a1_13)
                    value_16 = _roots.keep(value_15)
                local_t2p_l4975_9bd5e57b26_16 = _roots.bind(_Cell(value_16))
            with _roots.heap.statement_context:
                value_18 = local_t2p_l4968_ba26ea756f_0.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l4969_2122209352_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l4970_786444dcdf_2.get()
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l4971_656114e1e7_3.get()
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l4972_9678b4c25b_4.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_19, value_21, value_23, value_25, value_27)
                _roots.operands[-1].append(value_28)
                local_t2p_l4976_74bafde528_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l4976_74bafde528_28.get()
                _roots.operands[-1].append(value_30)
                if value_30 is None:
                    raise PortableFault(1, None)
                value_31 = value_30.get()
                _roots.operands[-1].append(value_31)
                value_32 = (value_31._fields[0].get() if value_31._addressed & (1 << 0) else value_31._fields[0])
                value_33 = _roots.keep(not (value_32))
                if value_33:
                    try:
                        value_34 = local_t2p_l4975_9bd5e57b26_16.get()
                        _roots.operands[0].append(value_34)
                        return value_34
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_35 = local_t2p_l4976_74bafde528_28.get()
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = local_t2p_l4976_74bafde528_28.get()
                _roots.operands[-1].append(value_39)
                if value_39 is None:
                    raise PortableFault(1, None)
                value_40 = value_39.get()
                _roots.operands[-1].append(value_40)
                value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_2a43c07b2c6b.fn_t2p_rt_css_animation_values_ts_cssAnimat_2398350ca6(state, value_38, value_42)
                _roots.operands[-1].append(value_43)
                local_t2p_l4977_b5e66d4efe_43 = _roots.bind(_Cell(value_43))
            with _roots.heap.statement_context:
                value_45 = local_t2p_l4977_b5e66d4efe_43.get()
                _roots.operands[-1].append(value_45)
                if value_45 is None:
                    raise PortableFault(1, None)
                value_46 = value_45.get()
                _roots.operands[-1].append(value_46)
                value_47 = (value_46._fields[0].get() if value_46._addressed & (1 << 0) else value_46._fields[0])
                value_48 = _roots.keep(not (value_47))
                if value_48:
                    with _roots.heap.statement_context:
                        value_49 = _Cell("t2p: invalid animation declaration reached computed-value selection")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_49)
                        _roots.operands[-1].append(value_50)
                else:
                    pass
            with _roots.heap.statement_context:
                value_51 = local_t2p_l4977_b5e66d4efe_43.get()
                _roots.operands[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _roots.operands[-1].append(value_52)
                value_53 = (value_52._fields[1].get() if value_52._addressed & (1 << 1) else value_52._fields[1])
                value_54 = value_53 == "initial"
                value_55 = value_54
                if not value_54:
                    value_56 = local_t2p_l4977_b5e66d4efe_43.get()
                    _roots.operands[-1].append(value_56)
                    if value_56 is None:
                        raise PortableFault(1, None)
                    value_57 = value_56.get()
                    _roots.operands[-1].append(value_57)
                    value_58 = (value_57._fields[1].get() if value_57._addressed & (1 << 1) else value_57._fields[1])
                    value_59 = value_58 == "unset"
                    value_55 = value_59
                if value_55:
                    try:
                        value_60 = local_t2p_l4975_9bd5e57b26_16.get()
                        _roots.operands[0].append(value_60)
                        return value_60
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_61 = local_t2p_l4977_b5e66d4efe_43.get()
                _roots.operands[-1].append(value_61)
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                _roots.operands[-1].append(value_62)
                value_63 = (value_62._fields[1].get() if value_62._addressed & (1 << 1) else value_62._fields[1])
                value_64 = value_63 == "inherit"
                if value_64:
                    with _roots.heap.statement_context:
                        value_65 = local_t2p_l4969_2122209352_1.get()
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = local_t2p_l4970_786444dcdf_2.get()
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_66, value_68)
                        _roots.operands[-1].append(value_69)
                        if value_69 is None:
                            raise PortableFault(1, None)
                        value_70 = value_69.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = (value_70._fields[5].get() if value_70._addressed & (1 << 5) else value_70._fields[5])
                        local_t2p_l4978_6295989631_71 = value_71
                    with _roots.heap.statement_context:
                        value_73 = local_t2p_l4978_6295989631_71
                        value_74 = value_73 >= 0.0
                        value_75 = value_74
                        if value_74:
                            value_76 = local_t2p_l4969_2122209352_1.get()
                            _roots.operands[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _roots.operands[-1].append(value_77)
                            value_78 = local_t2p_l4978_6295989631_71
                            value_79 = _Cell(value_78)
                            _roots.operands[-1].append(value_79)
                            value_80 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_77, value_79)
                            _roots.operands[-1].append(value_80)
                            if value_80 is None:
                                raise PortableFault(1, None)
                            value_81 = value_80.get()
                            _roots.operands[-1].append(value_81)
                            value_82 = (value_81._fields[2].get() if value_81._addressed & (1 << 2) else value_81._fields[2])
                            value_83 = value_82 != ""
                            value_75 = value_83
                        if value_75:
                            value_85 = local_t2p_l4968_ba26ea756f_0.get()
                            _roots.operands[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = local_t2p_l4969_2122209352_1.get()
                            _roots.operands[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _roots.operands[-1].append(value_88)
                            value_89 = local_t2p_l4978_6295989631_71
                            value_90 = _Cell(value_89)
                            _roots.operands[-1].append(value_90)
                            value_91 = local_t2p_l4971_656114e1e7_3.get()
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            value_93 = local_t2p_l4972_9678b4c25b_4.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _roots.operands[-1].append(value_94)
                            value_95 = local_t2p_l4973_5ac391e602_5.get()
                            value_96 = value_95 + 1.0
                            value_97 = _Cell(value_96)
                            _roots.operands[-1].append(value_97)
                            value_98 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_86, value_88, value_90, value_92, value_94, value_97)
                            _roots.operands[-1].append(value_98)
                            value_84 = value_98
                        else:
                            value_99 = local_t2p_l4975_9bd5e57b26_16.get()
                            _roots.operands[-1].append(value_99)
                            value_84 = value_99
                        _roots.operands[0].append(value_84)
                        return value_84
                else:
                    pass
            try:
                value_100 = local_t2p_l4977_b5e66d4efe_43.get()
                if value_100 is None:
                    raise PortableFault(1, None)
                value_101 = value_100.get()
                value_102 = (value_101._fields[2].get() if value_101._addressed & (1 << 2) else value_101._fields[2])
                _roots.operands[0].append(value_102)
                return value_102
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841 = False
def fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841(state, local_t2p_l4979_41f5800dbe_0, local_t2p_l4980_1dcee79976_1, local_t2p_l4981_9c05299ddb_2, local_t2p_l4982_347124378a_3) -> bool:
    "Generated function: fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841"
    global _linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841, unit_0e067794d24b, unit_73e301235121, unit_79b938eedb28, unit_bc6bfd611a40, unit_eb89fb697373
    if not _linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        from pcc_web.runtime.units.runtime_source import dom_document_3663275f73 as unit_bc6bfd611a40
        from pcc_web.runtime.units.runtime_source import browser_ascii_e5d3c36cd0 as unit_eb89fb697373
        _linked_fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841 = True
    with state._heap.frame(state, (local_t2p_l4979_41f5800dbe_0, local_t2p_l4980_1dcee79976_1, local_t2p_l4981_9c05299ddb_2, local_t2p_l4982_347124378a_3,)) as _roots:
        try:
            try:
                value_5 = local_t2p_l4981_9c05299ddb_2.get()
                local_t2p_l4983_71f7452db8_5 = value_5
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                while True:
                    try:
                        value_7 = local_t2p_l4983_71f7452db8_5
                        value_8 = value_7 >= 0.0
                        value_9 = value_8
                    finally:
                        _roots.heap.poll()
                    if not value_9:
                        break
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_10 = local_t2p_l4980_1dcee79976_1.get()
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = local_t2p_l4983_71f7452db8_5
                                value_13 = _Cell(value_12)
                                _roots.operands[-1].append(value_13)
                                value_14 = unit_bc6bfd611a40.fn_t2p_rt_dom_document_ts_jsDomNode_2857____1657b28290(state, value_11, value_13)
                                _roots.operands[-1].append(value_14)
                                local_t2p_l4984_0ab21c1248_14 = _roots.bind(_Cell(value_14))
                            with _roots.heap.statement_context:
                                value_16 = local_t2p_l4984_0ab21c1248_14.get()
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = (value_17._fields[2].get() if value_17._addressed & (1 << 2) else value_17._fields[2])
                                value_19 = value_18 != ""
                                if value_19:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_20 = local_t2p_l4979_41f5800dbe_0.get()
                                            _roots.operands[-1].append(value_20)
                                            value_21 = _Cell(value_20)
                                            _roots.operands[-1].append(value_21)
                                            value_22 = local_t2p_l4980_1dcee79976_1.get()
                                            _roots.operands[-1].append(value_22)
                                            value_23 = _Cell(value_22)
                                            _roots.operands[-1].append(value_23)
                                            value_24 = local_t2p_l4983_71f7452db8_5
                                            value_25 = _Cell(value_24)
                                            _roots.operands[-1].append(value_25)
                                            value_26 = _Cell("display")
                                            _roots.operands[-1].append(value_26)
                                            value_27 = local_t2p_l4982_347124378a_3.get()
                                            _roots.operands[-1].append(value_27)
                                            value_28 = _Cell(value_27)
                                            _roots.operands[-1].append(value_28)
                                            value_29 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_21, value_23, value_25, value_26, value_28)
                                            _roots.operands[-1].append(value_29)
                                            local_t2p_l4985_8f5132e604_29 = _roots.bind(_Cell(value_29))
                                        with _roots.heap.statement_context:
                                            value_31 = local_t2p_l4985_8f5132e604_29.get()
                                            _roots.operands[-1].append(value_31)
                                            if value_31 is None:
                                                raise PortableFault(1, None)
                                            value_32 = value_31.get()
                                            _roots.operands[-1].append(value_32)
                                            value_33 = (value_32._fields[0].get() if value_32._addressed & (1 << 0) else value_32._fields[0])
                                            if value_33:
                                                def value_34():
                                                    nonlocal local_t2p_l4983_71f7452db8_5
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_35 = local_t2p_l4985_8f5132e604_29.get()
                                                            _roots.operands[-1].append(value_35)
                                                            if value_35 is None:
                                                                raise PortableFault(1, None)
                                                            value_36 = value_35.get()
                                                            _roots.operands[-1].append(value_36)
                                                            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                                                            _roots.operands[-1].append(value_37)
                                                            value_38 = _Cell(value_37)
                                                            _roots.operands[-1].append(value_38)
                                                            value_39 = local_t2p_l4985_8f5132e604_29.get()
                                                            _roots.operands[-1].append(value_39)
                                                            if value_39 is None:
                                                                raise PortableFault(1, None)
                                                            value_40 = value_39.get()
                                                            _roots.operands[-1].append(value_40)
                                                            value_41 = (value_40._fields[2].get() if value_40._addressed & (1 << 2) else value_40._fields[2])
                                                            value_42 = _Cell(value_41)
                                                            _roots.operands[-1].append(value_42)
                                                            value_43 = _Cell("value")
                                                            _roots.operands[-1].append(value_43)
                                                            value_44 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_38, value_42, value_43)
                                                            local_t2p_l4986_fbf36d5d91_44 = value_44
                                                        with _roots.heap.statement_context:
                                                            value_46 = local_t2p_l4985_8f5132e604_29.get()
                                                            _roots.operands[-1].append(value_46)
                                                            if value_46 is None:
                                                                raise PortableFault(1, None)
                                                            value_47 = value_46.get()
                                                            _roots.operands[-1].append(value_47)
                                                            value_48 = (value_47._fields[1].get() if value_47._addressed & (1 << 1) else value_47._fields[1])
                                                            _roots.operands[-1].append(value_48)
                                                            value_49 = _Cell(value_48)
                                                            _roots.operands[-1].append(value_49)
                                                            value_50 = local_t2p_l4985_8f5132e604_29.get()
                                                            _roots.operands[-1].append(value_50)
                                                            if value_50 is None:
                                                                raise PortableFault(1, None)
                                                            value_51 = value_50.get()
                                                            _roots.operands[-1].append(value_51)
                                                            value_52 = (value_51._fields[1].get() if value_51._addressed & (1 << 1) else value_51._fields[1])
                                                            _roots.operands[-1].append(value_52)
                                                            value_53 = _Cell(value_52)
                                                            _roots.operands[-1].append(value_53)
                                                            value_54 = local_t2p_l4986_fbf36d5d91_44
                                                            value_55 = _Cell(value_54)
                                                            _roots.operands[-1].append(value_55)
                                                            value_56 = _Cell("children")
                                                            _roots.operands[-1].append(value_56)
                                                            value_57 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_53, value_55, value_56)
                                                            value_58 = _Cell(value_57)
                                                            _roots.operands[-1].append(value_58)
                                                            value_59 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_49, value_58)
                                                            _roots.operands[-1].append(value_59)
                                                            local_t2p_l4987_a4d42c3c58_59 = _roots.bind(_Cell(value_59))
                                                        with _roots.heap.statement_context:
                                                            value_61 = local_t2p_l4987_a4d42c3c58_59.get()
                                                            _roots.operands[-1].append(value_61)
                                                            if value_61 is None:
                                                                raise PortableFault(1, None)
                                                            value_62 = value_61.get()
                                                            _roots.operands[-1].append(value_62)
                                                            value_63 = _roots.keep(len(value_62.cells))
                                                            value_64 = int(value_63) & ((1 << 64) - 1)
                                                            value_65 = float(value_64)
                                                            value_66 = value_65 != 1.0
                                                            value_67 = value_66
                                                            if not value_66:
                                                                value_68 = local_t2p_l4985_8f5132e604_29.get()
                                                                _roots.operands[-1].append(value_68)
                                                                if value_68 is None:
                                                                    raise PortableFault(1, None)
                                                                value_69 = value_68.get()
                                                                _roots.operands[-1].append(value_69)
                                                                value_70 = (value_69._fields[1].get() if value_69._addressed & (1 << 1) else value_69._fields[1])
                                                                _roots.operands[-1].append(value_70)
                                                                value_71 = _Cell(value_70)
                                                                _roots.operands[-1].append(value_71)
                                                                value_72 = local_t2p_l4987_a4d42c3c58_59.get()
                                                                _roots.operands[-1].append(value_72)
                                                                if value_72 is None:
                                                                    raise PortableFault(1, None)
                                                                value_73 = value_72.get()
                                                                _roots.operands[-1].append(value_73)
                                                                value_74 = _roots.keep(0.0)
                                                                if math.isnan(value_74):
                                                                    value_74 = 0
                                                                elif math.isinf(value_74):
                                                                    value_74 = ((1 << 64) - 1) if value_74 > 0 else 0
                                                                else:
                                                                    value_74 = int(value_74)
                                                                value_75 = int(value_74) & ((1 << 64) - 1)
                                                                if value_75 < 0 or value_75 >= len(value_73.cells):
                                                                    raise PortableFault(1, None)
                                                                value_76 = value_73.cells[value_75].get()
                                                                value_77 = _Cell(value_76)
                                                                _roots.operands[-1].append(value_77)
                                                                value_78 = _Cell("type")
                                                                _roots.operands[-1].append(value_78)
                                                                value_79 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_71, value_77, value_78)
                                                                value_80 = value_79 != "Identifier"
                                                                value_67 = value_80
                                                            if value_67:
                                                                with _roots.heap.statement_context:
                                                                    value_81 = _Cell("t2p: display requires its original computed-value profile")
                                                                    _roots.operands[-1].append(value_81)
                                                                    value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_81)
                                                                    _roots.operands[-1].append(value_82)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_83 = local_t2p_l4985_8f5132e604_29.get()
                                                            _roots.operands[-1].append(value_83)
                                                            if value_83 is None:
                                                                raise PortableFault(1, None)
                                                            value_84 = value_83.get()
                                                            _roots.operands[-1].append(value_84)
                                                            value_85 = (value_84._fields[1].get() if value_84._addressed & (1 << 1) else value_84._fields[1])
                                                            _roots.operands[-1].append(value_85)
                                                            value_86 = _Cell(value_85)
                                                            _roots.operands[-1].append(value_86)
                                                            value_87 = local_t2p_l4987_a4d42c3c58_59.get()
                                                            _roots.operands[-1].append(value_87)
                                                            if value_87 is None:
                                                                raise PortableFault(1, None)
                                                            value_88 = value_87.get()
                                                            _roots.operands[-1].append(value_88)
                                                            value_89 = _roots.keep(0.0)
                                                            if math.isnan(value_89):
                                                                value_89 = 0
                                                            elif math.isinf(value_89):
                                                                value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                            else:
                                                                value_89 = int(value_89)
                                                            value_90 = int(value_89) & ((1 << 64) - 1)
                                                            if value_90 < 0 or value_90 >= len(value_88.cells):
                                                                raise PortableFault(1, None)
                                                            value_91 = value_88.cells[value_90].get()
                                                            value_92 = _Cell(value_91)
                                                            _roots.operands[-1].append(value_92)
                                                            value_93 = _Cell("name")
                                                            _roots.operands[-1].append(value_93)
                                                            value_94 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_86, value_92, value_93)
                                                            value_95 = _Cell(value_94)
                                                            _roots.operands[-1].append(value_95)
                                                            value_96 = unit_eb89fb697373.fn_t2p_rt_browser_ascii_ts_jsBrowserAsciiLo_30bcc6e1fe(state, value_95)
                                                            local_t2p_l4988_b2b8d4f60c_96 = value_96
                                                        with _roots.heap.statement_context:
                                                            value_98 = local_t2p_l4988_b2b8d4f60c_96
                                                            value_99 = value_98 == "none"
                                                            if value_99:
                                                                with _roots.heap.statement_context:
                                                                    raise _Return(False)
                                                            else:
                                                                pass
                                                        with _roots.heap.statement_context:
                                                            value_100 = local_t2p_l4988_b2b8d4f60c_96
                                                            value_101 = value_100 != "block"
                                                            value_102 = value_101
                                                            if value_101:
                                                                value_103 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_104 = value_103 != "inline"
                                                                value_102 = value_104
                                                            value_105 = value_102
                                                            if value_102:
                                                                value_106 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_107 = value_106 != "inline-block"
                                                                value_105 = value_107
                                                            value_108 = value_105
                                                            if value_105:
                                                                value_109 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_110 = value_109 != "flex"
                                                                value_108 = value_110
                                                            value_111 = value_108
                                                            if value_108:
                                                                value_112 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_113 = value_112 != "inline-flex"
                                                                value_111 = value_113
                                                            value_114 = value_111
                                                            if value_111:
                                                                value_115 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_116 = value_115 != "grid"
                                                                value_114 = value_116
                                                            value_117 = value_114
                                                            if value_114:
                                                                value_118 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_119 = value_118 != "initial"
                                                                value_117 = value_119
                                                            value_120 = value_117
                                                            if value_117:
                                                                value_121 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_122 = value_121 != "unset"
                                                                value_120 = value_122
                                                            value_123 = value_120
                                                            if value_120:
                                                                value_124 = local_t2p_l4988_b2b8d4f60c_96
                                                                value_125 = value_124 != "inherit"
                                                                value_123 = value_125
                                                            if value_123:
                                                                with _roots.heap.statement_context:
                                                                    value_126 = local_t2p_l4988_b2b8d4f60c_96
                                                                    value_127 = "t2p: CSS display value requires admission: " + value_126
                                                                    value_128 = _Cell(value_127)
                                                                    _roots.operands[-1].append(value_128)
                                                                    value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_128)
                                                                    _roots.operands[-1].append(value_129)
                                                            else:
                                                                pass
                                                value_34()
                                            else:
                                                def value_130():
                                                    nonlocal local_t2p_l4983_71f7452db8_5
                                                    with _roots.heap.statement_context:
                                                        value_131 = local_t2p_l4984_0ab21c1248_14.get()
                                                        _roots.operands[-1].append(value_131)
                                                        if value_131 is None:
                                                            raise PortableFault(1, None)
                                                        value_132 = value_131.get()
                                                        _roots.operands[-1].append(value_132)
                                                        value_133 = (value_132._fields[3].get() if value_132._addressed & (1 << 3) else value_132._fields[3])
                                                        value_134 = value_133 == "http://www.w3.org/1999/xhtml"
                                                        value_135 = value_134
                                                        if value_134:
                                                            value_136 = local_t2p_l4984_0ab21c1248_14.get()
                                                            _roots.operands[-1].append(value_136)
                                                            if value_136 is None:
                                                                raise PortableFault(1, None)
                                                            value_137 = value_136.get()
                                                            _roots.operands[-1].append(value_137)
                                                            value_138 = (value_137._fields[2].get() if value_137._addressed & (1 << 2) else value_137._fields[2])
                                                            value_139 = value_138 == "head"
                                                            value_140 = value_139
                                                            if not value_139:
                                                                value_141 = local_t2p_l4984_0ab21c1248_14.get()
                                                                _roots.operands[-1].append(value_141)
                                                                if value_141 is None:
                                                                    raise PortableFault(1, None)
                                                                value_142 = value_141.get()
                                                                _roots.operands[-1].append(value_142)
                                                                value_143 = (value_142._fields[2].get() if value_142._addressed & (1 << 2) else value_142._fields[2])
                                                                value_144 = value_143 == "style"
                                                                value_140 = value_144
                                                            value_145 = value_140
                                                            if not value_140:
                                                                value_146 = local_t2p_l4984_0ab21c1248_14.get()
                                                                _roots.operands[-1].append(value_146)
                                                                if value_146 is None:
                                                                    raise PortableFault(1, None)
                                                                value_147 = value_146.get()
                                                                _roots.operands[-1].append(value_147)
                                                                value_148 = (value_147._fields[2].get() if value_147._addressed & (1 << 2) else value_147._fields[2])
                                                                value_149 = value_148 == "script"
                                                                value_145 = value_149
                                                            value_150 = value_145
                                                            if not value_145:
                                                                value_151 = local_t2p_l4984_0ab21c1248_14.get()
                                                                _roots.operands[-1].append(value_151)
                                                                if value_151 is None:
                                                                    raise PortableFault(1, None)
                                                                value_152 = value_151.get()
                                                                _roots.operands[-1].append(value_152)
                                                                value_153 = (value_152._fields[2].get() if value_152._addressed & (1 << 2) else value_152._fields[2])
                                                                value_154 = value_153 == "link"
                                                                value_150 = value_154
                                                            value_155 = value_150
                                                            if not value_150:
                                                                value_156 = local_t2p_l4984_0ab21c1248_14.get()
                                                                _roots.operands[-1].append(value_156)
                                                                if value_156 is None:
                                                                    raise PortableFault(1, None)
                                                                value_157 = value_156.get()
                                                                _roots.operands[-1].append(value_157)
                                                                value_158 = (value_157._fields[2].get() if value_157._addressed & (1 << 2) else value_157._fields[2])
                                                                value_159 = value_158 == "meta"
                                                                value_155 = value_159
                                                            value_160 = value_155
                                                            if not value_155:
                                                                value_161 = local_t2p_l4984_0ab21c1248_14.get()
                                                                _roots.operands[-1].append(value_161)
                                                                if value_161 is None:
                                                                    raise PortableFault(1, None)
                                                                value_162 = value_161.get()
                                                                _roots.operands[-1].append(value_162)
                                                                value_163 = (value_162._fields[2].get() if value_162._addressed & (1 << 2) else value_162._fields[2])
                                                                value_164 = value_163 == "title"
                                                                value_160 = value_164
                                                            value_135 = value_160
                                                        if value_135:
                                                            with _roots.heap.statement_context:
                                                                raise _Return(False)
                                                        else:
                                                            pass
                                                value_130()
                                        with _roots.heap.statement_context:
                                            value_165 = local_t2p_l4979_41f5800dbe_0.get()
                                            _roots.operands[-1].append(value_165)
                                            value_166 = _Cell(value_165)
                                            _roots.operands[-1].append(value_166)
                                            value_167 = local_t2p_l4980_1dcee79976_1.get()
                                            _roots.operands[-1].append(value_167)
                                            value_168 = _Cell(value_167)
                                            _roots.operands[-1].append(value_168)
                                            value_169 = local_t2p_l4983_71f7452db8_5
                                            value_170 = _Cell(value_169)
                                            _roots.operands[-1].append(value_170)
                                            value_171 = _Cell("content-visibility")
                                            _roots.operands[-1].append(value_171)
                                            value_172 = local_t2p_l4982_347124378a_3.get()
                                            _roots.operands[-1].append(value_172)
                                            value_173 = _Cell(value_172)
                                            _roots.operands[-1].append(value_173)
                                            value_174 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_166, value_168, value_170, value_171, value_173)
                                            _roots.operands[-1].append(value_174)
                                            local_t2p_l4989_b29631f5a9_174 = _roots.bind(_Cell(value_174))
                                        with _roots.heap.statement_context:
                                            value_176 = local_t2p_l4989_b29631f5a9_174.get()
                                            _roots.operands[-1].append(value_176)
                                            if value_176 is None:
                                                raise PortableFault(1, None)
                                            value_177 = value_176.get()
                                            _roots.operands[-1].append(value_177)
                                            value_178 = (value_177._fields[0].get() if value_177._addressed & (1 << 0) else value_177._fields[0])
                                            if value_178:
                                                def value_179():
                                                    nonlocal local_t2p_l4983_71f7452db8_5
                                                    with _roots.heap.statement_context:
                                                        value_180 = _Cell("t2p: content visibility requires its native rendering owner")
                                                        _roots.operands[-1].append(value_180)
                                                        value_181 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_180)
                                                        _roots.operands[-1].append(value_181)
                                                value_179()
                                            else:
                                                pass
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_182 = local_t2p_l4983_71f7452db8_5
                                value_183 = value_182 == 0.0
                                if value_183:
                                    try:
                                        return True
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                            try:
                                value_184 = local_t2p_l4984_0ab21c1248_14.get()
                                if value_184 is None:
                                    raise PortableFault(1, None)
                                value_185 = value_184.get()
                                value_186 = (value_185._fields[5].get() if value_185._addressed & (1 << 5) else value_185._fields[5])
                                local_t2p_l4983_71f7452db8_5 = value_186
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
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9 = False
def fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9(state, local_t2p_l4990_71c915dc7b_0, local_t2p_l4991_f612db7398_1, local_t2p_l4992_a54e8a09a6_2, local_t2p_l4993_c1ea911e88_3):
    "Generated function: fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9"
    global _linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9, unit_0e067794d24b, unit_2a43c07b2c6b, unit_73e301235121, unit_79b938eedb28
    if not _linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9:
        from pcc_web.runtime.units.runtime_source import css_data_1ac2b14d57 as unit_0e067794d24b
        from pcc_web.runtime.units.runtime_source import css_animation_values_05f1d5d21f as unit_2a43c07b2c6b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_web.runtime.units.runtime_source import css_cascade_279dbc31d8 as unit_79b938eedb28
        _linked_fn_t2p_rt_css_animation_style_ts_cssAnimati_a5c7228ef9 = True
    with state._heap.frame(state, (local_t2p_l4990_71c915dc7b_0, local_t2p_l4991_f612db7398_1, local_t2p_l4992_a54e8a09a6_2, local_t2p_l4993_c1ea911e88_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_5 = _Vector([], 0)
                        local_t2p_l4994_f9fa0f8469_5 = _roots.bind(_Cell(value_5))
                    finally:
                        _roots.heap.poll()
                    value_7 = _roots.keep(local_t2p_l4994_f9fa0f8469_5)
                    value_8 = _roots.keep(value_7)
                local_t2p_l4995_e2fd13509d_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l4992_a54e8a09a6_2.get()
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_css_animation_style_ts_cssDisplay_acad267841(state, value_11, value_13, value_15, value_17)
                value_19 = _roots.keep(not (value_18))
                if value_19:
                    try:
                        value_20 = local_t2p_l4995_e2fd13509d_8.get()
                        _roots.operands[0].append(value_20)
                        return value_20
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l4992_a54e8a09a6_2.get()
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("transition")
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssWinning_8933____8f90451354(state, value_22, value_24, value_26, value_27, value_29)
                _roots.operands[-1].append(value_30)
                local_t2p_l4996_fe056ef140_30 = _roots.bind(_Cell(value_30))
            with _roots.heap.statement_context:
                value_32 = local_t2p_l4996_fe056ef140_30.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[0].get() if value_33._addressed & (1 << 0) else value_33._fields[0])
                if value_34:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_35 = local_t2p_l4996_fe056ef140_30.get()
                            _roots.operands[-1].append(value_35)
                            if value_35 is None:
                                raise PortableFault(1, None)
                            value_36 = value_35.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = (value_36._fields[1].get() if value_36._addressed & (1 << 1) else value_36._fields[1])
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = local_t2p_l4996_fe056ef140_30.get()
                            _roots.operands[-1].append(value_39)
                            if value_39 is None:
                                raise PortableFault(1, None)
                            value_40 = value_39.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = (value_40._fields[1].get() if value_40._addressed & (1 << 1) else value_40._fields[1])
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = local_t2p_l4996_fe056ef140_30.get()
                            _roots.operands[-1].append(value_43)
                            if value_43 is None:
                                raise PortableFault(1, None)
                            value_44 = value_43.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = (value_44._fields[1].get() if value_44._addressed & (1 << 1) else value_44._fields[1])
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = local_t2p_l4996_fe056ef140_30.get()
                            _roots.operands[-1].append(value_47)
                            if value_47 is None:
                                raise PortableFault(1, None)
                            value_48 = value_47.get()
                            _roots.operands[-1].append(value_48)
                            value_49 = (value_48._fields[2].get() if value_48._addressed & (1 << 2) else value_48._fields[2])
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            value_51 = _Cell("value")
                            _roots.operands[-1].append(value_51)
                            value_52 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_46, value_50, value_51)
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell("children")
                            _roots.operands[-1].append(value_54)
                            value_55 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssField_1314____bda22e47e2(state, value_42, value_53, value_54)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssItems_1932____2bfb731fdb(state, value_38, value_56)
                            _roots.operands[-1].append(value_57)
                            local_t2p_l4997_8892c74011_57 = _roots.bind(_Cell(value_57))
                        with _roots.heap.statement_context:
                            value_59 = local_t2p_l4997_8892c74011_57.get()
                            _roots.operands[-1].append(value_59)
                            if value_59 is None:
                                raise PortableFault(1, None)
                            value_60 = value_59.get()
                            _roots.operands[-1].append(value_60)
                            value_61 = _roots.keep(len(value_60.cells))
                            value_62 = int(value_61) & ((1 << 64) - 1)
                            value_63 = float(value_62)
                            value_64 = value_63 != 1.0
                            value_65 = value_64
                            if not value_64:
                                value_66 = local_t2p_l4996_fe056ef140_30.get()
                                _roots.operands[-1].append(value_66)
                                if value_66 is None:
                                    raise PortableFault(1, None)
                                value_67 = value_66.get()
                                _roots.operands[-1].append(value_67)
                                value_68 = (value_67._fields[1].get() if value_67._addressed & (1 << 1) else value_67._fields[1])
                                _roots.operands[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = local_t2p_l4997_8892c74011_57.get()
                                _roots.operands[-1].append(value_70)
                                if value_70 is None:
                                    raise PortableFault(1, None)
                                value_71 = value_70.get()
                                _roots.operands[-1].append(value_71)
                                value_72 = _roots.keep(0.0)
                                if math.isnan(value_72):
                                    value_72 = 0
                                elif math.isinf(value_72):
                                    value_72 = ((1 << 64) - 1) if value_72 > 0 else 0
                                else:
                                    value_72 = int(value_72)
                                value_73 = int(value_72) & ((1 << 64) - 1)
                                if value_73 < 0 or value_73 >= len(value_71.cells):
                                    raise PortableFault(1, None)
                                value_74 = value_71.cells[value_73].get()
                                value_75 = _Cell(value_74)
                                _roots.operands[-1].append(value_75)
                                value_76 = _Cell("type")
                                _roots.operands[-1].append(value_76)
                                value_77 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_69, value_75, value_76)
                                value_78 = value_77 != "Identifier"
                                value_65 = value_78
                            value_79 = value_65
                            if not value_65:
                                value_80 = local_t2p_l4996_fe056ef140_30.get()
                                _roots.operands[-1].append(value_80)
                                if value_80 is None:
                                    raise PortableFault(1, None)
                                value_81 = value_80.get()
                                _roots.operands[-1].append(value_81)
                                value_82 = (value_81._fields[1].get() if value_81._addressed & (1 << 1) else value_81._fields[1])
                                _roots.operands[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _roots.operands[-1].append(value_83)
                                value_84 = local_t2p_l4997_8892c74011_57.get()
                                _roots.operands[-1].append(value_84)
                                if value_84 is None:
                                    raise PortableFault(1, None)
                                value_85 = value_84.get()
                                _roots.operands[-1].append(value_85)
                                value_86 = _roots.keep(0.0)
                                if math.isnan(value_86):
                                    value_86 = 0
                                elif math.isinf(value_86):
                                    value_86 = ((1 << 64) - 1) if value_86 > 0 else 0
                                else:
                                    value_86 = int(value_86)
                                value_87 = int(value_86) & ((1 << 64) - 1)
                                if value_87 < 0 or value_87 >= len(value_85.cells):
                                    raise PortableFault(1, None)
                                value_88 = value_85.cells[value_87].get()
                                value_89 = _Cell(value_88)
                                _roots.operands[-1].append(value_89)
                                value_90 = _Cell("name")
                                _roots.operands[-1].append(value_90)
                                value_91 = unit_0e067794d24b.fn_t2p_rt_css_data_ts_cssString_1813____1631d01f6d(state, value_83, value_89, value_90)
                                value_92 = value_91 != "none"
                                value_79 = value_92
                            if value_79:
                                with _roots.heap.statement_context:
                                    value_93 = _Cell("t2p: CSS transitions require their original style-change protocol")
                                    _roots.operands[-1].append(value_93)
                                    value_94 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_93)
                                    _roots.operands[-1].append(value_94)
                            else:
                                pass
                else:
                    pass
            with _roots.heap.statement_context:
                value_95 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_95)
                value_96 = _Cell(value_95)
                _roots.operands[-1].append(value_96)
                value_97 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_97)
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = local_t2p_l4992_a54e8a09a6_2.get()
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                value_101 = _Cell("animation-name")
                _roots.operands[-1].append(value_101)
                value_102 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_102)
                value_103 = _Cell(value_102)
                _roots.operands[-1].append(value_103)
                value_104 = _Cell(0.0)
                _roots.operands[-1].append(value_104)
                value_105 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_96, value_98, value_100, value_101, value_103, value_104)
                _roots.operands[-1].append(value_105)
                local_t2p_l4998_4bced44001_105 = _roots.bind(_Cell(value_105))
            with _roots.heap.statement_context:
                value_107 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_107)
                value_108 = _Cell(value_107)
                _roots.operands[-1].append(value_108)
                value_109 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_109)
                value_110 = _Cell(value_109)
                _roots.operands[-1].append(value_110)
                value_111 = local_t2p_l4992_a54e8a09a6_2.get()
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                value_113 = _Cell("animation-duration")
                _roots.operands[-1].append(value_113)
                value_114 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_114)
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = _Cell(0.0)
                _roots.operands[-1].append(value_116)
                value_117 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_108, value_110, value_112, value_113, value_115, value_116)
                _roots.operands[-1].append(value_117)
                local_t2p_l4999_18216b367d_117 = _roots.bind(_Cell(value_117))
            with _roots.heap.statement_context:
                value_119 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_119)
                value_120 = _Cell(value_119)
                _roots.operands[-1].append(value_120)
                value_121 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_121)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                value_123 = local_t2p_l4992_a54e8a09a6_2.get()
                value_124 = _Cell(value_123)
                _roots.operands[-1].append(value_124)
                value_125 = _Cell("animation-delay")
                _roots.operands[-1].append(value_125)
                value_126 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_126)
                value_127 = _Cell(value_126)
                _roots.operands[-1].append(value_127)
                value_128 = _Cell(0.0)
                _roots.operands[-1].append(value_128)
                value_129 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_120, value_122, value_124, value_125, value_127, value_128)
                _roots.operands[-1].append(value_129)
                local_t2p_l5000_4b60499d75_129 = _roots.bind(_Cell(value_129))
            with _roots.heap.statement_context:
                value_131 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_131)
                value_132 = _Cell(value_131)
                _roots.operands[-1].append(value_132)
                value_133 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_133)
                value_134 = _Cell(value_133)
                _roots.operands[-1].append(value_134)
                value_135 = local_t2p_l4992_a54e8a09a6_2.get()
                value_136 = _Cell(value_135)
                _roots.operands[-1].append(value_136)
                value_137 = _Cell("animation-iteration-count")
                _roots.operands[-1].append(value_137)
                value_138 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_138)
                value_139 = _Cell(value_138)
                _roots.operands[-1].append(value_139)
                value_140 = _Cell(0.0)
                _roots.operands[-1].append(value_140)
                value_141 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_132, value_134, value_136, value_137, value_139, value_140)
                _roots.operands[-1].append(value_141)
                local_t2p_l5001_df877f9226_141 = _roots.bind(_Cell(value_141))
            with _roots.heap.statement_context:
                value_143 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_143)
                value_144 = _Cell(value_143)
                _roots.operands[-1].append(value_144)
                value_145 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_145)
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = local_t2p_l4992_a54e8a09a6_2.get()
                value_148 = _Cell(value_147)
                _roots.operands[-1].append(value_148)
                value_149 = _Cell("animation-direction")
                _roots.operands[-1].append(value_149)
                value_150 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_150)
                value_151 = _Cell(value_150)
                _roots.operands[-1].append(value_151)
                value_152 = _Cell(0.0)
                _roots.operands[-1].append(value_152)
                value_153 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_144, value_146, value_148, value_149, value_151, value_152)
                _roots.operands[-1].append(value_153)
                local_t2p_l5002_d499ec5f53_153 = _roots.bind(_Cell(value_153))
            with _roots.heap.statement_context:
                value_155 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_155)
                value_156 = _Cell(value_155)
                _roots.operands[-1].append(value_156)
                value_157 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_157)
                value_158 = _Cell(value_157)
                _roots.operands[-1].append(value_158)
                value_159 = local_t2p_l4992_a54e8a09a6_2.get()
                value_160 = _Cell(value_159)
                _roots.operands[-1].append(value_160)
                value_161 = _Cell("animation-fill-mode")
                _roots.operands[-1].append(value_161)
                value_162 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_162)
                value_163 = _Cell(value_162)
                _roots.operands[-1].append(value_163)
                value_164 = _Cell(0.0)
                _roots.operands[-1].append(value_164)
                value_165 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_156, value_158, value_160, value_161, value_163, value_164)
                _roots.operands[-1].append(value_165)
                local_t2p_l5003_fab849d378_165 = _roots.bind(_Cell(value_165))
            with _roots.heap.statement_context:
                value_167 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_167)
                value_168 = _Cell(value_167)
                _roots.operands[-1].append(value_168)
                value_169 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_169)
                value_170 = _Cell(value_169)
                _roots.operands[-1].append(value_170)
                value_171 = local_t2p_l4992_a54e8a09a6_2.get()
                value_172 = _Cell(value_171)
                _roots.operands[-1].append(value_172)
                value_173 = _Cell("animation-timing-function")
                _roots.operands[-1].append(value_173)
                value_174 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_174)
                value_175 = _Cell(value_174)
                _roots.operands[-1].append(value_175)
                value_176 = _Cell(0.0)
                _roots.operands[-1].append(value_176)
                value_177 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_168, value_170, value_172, value_173, value_175, value_176)
                _roots.operands[-1].append(value_177)
                local_t2p_l5004_4ebd239472_177 = _roots.bind(_Cell(value_177))
            with _roots.heap.statement_context:
                value_179 = local_t2p_l4990_71c915dc7b_0.get()
                _roots.operands[-1].append(value_179)
                value_180 = _Cell(value_179)
                _roots.operands[-1].append(value_180)
                value_181 = local_t2p_l4991_f612db7398_1.get()
                _roots.operands[-1].append(value_181)
                value_182 = _Cell(value_181)
                _roots.operands[-1].append(value_182)
                value_183 = local_t2p_l4992_a54e8a09a6_2.get()
                value_184 = _Cell(value_183)
                _roots.operands[-1].append(value_184)
                value_185 = _Cell("animation-play-state")
                _roots.operands[-1].append(value_185)
                value_186 = local_t2p_l4993_c1ea911e88_3.get()
                _roots.operands[-1].append(value_186)
                value_187 = _Cell(value_186)
                _roots.operands[-1].append(value_187)
                value_188 = _Cell(0.0)
                _roots.operands[-1].append(value_188)
                value_189 = fn_t2p_rt_css_animation_style_ts_property_5_f18cd39b8f(state, value_180, value_182, value_184, value_185, value_187, value_188)
                _roots.operands[-1].append(value_189)
                local_t2p_l5005_823c40f64e_189 = _roots.bind(_Cell(value_189))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l5006_6928824cb9_190 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_192 = local_t2p_l5006_6928824cb9_190
                            value_193 = local_t2p_l4998_4bced44001_105.get()
                            if value_193 is None:
                                raise PortableFault(1, None)
                            value_194 = value_193.get()
                            value_195 = len(value_194.cells)
                            value_196 = int(value_195) & ((1 << 64) - 1)
                            value_197 = float(value_196)
                            value_198 = value_192 < value_197
                            value_199 = value_198
                        finally:
                            _roots.heap.poll()
                        if not value_199:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_200 = local_t2p_l4998_4bced44001_105.get()
                                    if value_200 is None:
                                        raise PortableFault(1, None)
                                    value_201 = value_200.get()
                                    value_202 = local_t2p_l5006_6928824cb9_190
                                    value_203 = value_202
                                    if math.isnan(value_203):
                                        value_203 = 0
                                    elif math.isinf(value_203):
                                        value_203 = ((1 << 64) - 1) if value_203 > 0 else 0
                                    else:
                                        value_203 = int(value_203)
                                    value_204 = int(value_203) & ((1 << 64) - 1)
                                    if value_204 < 0 or value_204 >= len(value_201.cells):
                                        raise PortableFault(1, None)
                                    value_205 = value_201.cells[value_204].get()
                                    if value_205 is None:
                                        raise PortableFault(1, None)
                                    value_206 = value_205.get()
                                    value_207 = (value_206._fields[0].get() if value_206._addressed & (1 << 0) else value_206._fields[0])
                                    local_t2p_l5007_d9cdfafe1f_207 = value_207
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_209 = local_t2p_l5007_d9cdfafe1f_207
                                    value_210 = value_209 == ""
                                    if value_210:
                                        def value_211():
                                            nonlocal local_t2p_l5006_6928824cb9_190, local_t2p_l5007_d9cdfafe1f_207
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_211()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_212 = local_t2p_l4990_71c915dc7b_0.get()
                                    _roots.operands[-1].append(value_212)
                                    value_213 = _Cell(value_212)
                                    _roots.operands[-1].append(value_213)
                                    value_214 = local_t2p_l5007_d9cdfafe1f_207
                                    value_215 = _Cell(value_214)
                                    _roots.operands[-1].append(value_215)
                                    value_216 = local_t2p_l4993_c1ea911e88_3.get()
                                    _roots.operands[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _roots.operands[-1].append(value_217)
                                    value_218 = unit_79b938eedb28.fn_t2p_rt_css_cascade_ts_cssKeyframe_10687__9c78a4db63(state, value_213, value_215, value_217)
                                    local_t2p_l5008_55e0f246c4_218 = value_218
                                with _roots.heap.statement_context:
                                    value_220 = local_t2p_l5008_55e0f246c4_218
                                    value_221 = value_220 < 0.0
                                    if value_221:
                                        def value_222():
                                            nonlocal local_t2p_l5006_6928824cb9_190, local_t2p_l5007_d9cdfafe1f_207, local_t2p_l5008_55e0f246c4_218
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_222()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_223 = local_t2p_l5007_d9cdfafe1f_207
                                            value_224 = local_t2p_l4999_18216b367d_117.get()
                                            if value_224 is None:
                                                raise PortableFault(1, None)
                                            value_225 = value_224.get()
                                            value_226 = local_t2p_l5006_6928824cb9_190
                                            value_227 = local_t2p_l4999_18216b367d_117.get()
                                            if value_227 is None:
                                                raise PortableFault(1, None)
                                            value_228 = value_227.get()
                                            value_229 = len(value_228.cells)
                                            value_230 = int(value_229) & ((1 << 64) - 1)
                                            value_231 = float(value_230)
                                            if value_231 == 0.0:
                                                value_232 = float('nan')
                                            else:
                                                try:
                                                    value_232 = math.fmod(value_226, value_231)
                                                except ValueError:
                                                    value_232 = float('nan')
                                            value_233 = value_232
                                            if math.isnan(value_233):
                                                value_233 = 0
                                            elif math.isinf(value_233):
                                                value_233 = ((1 << 64) - 1) if value_233 > 0 else 0
                                            else:
                                                value_233 = int(value_233)
                                            value_234 = int(value_233) & ((1 << 64) - 1)
                                            if value_234 < 0 or value_234 >= len(value_225.cells):
                                                raise PortableFault(1, None)
                                            value_235 = value_225.cells[value_234].get()
                                            if value_235 is None:
                                                raise PortableFault(1, None)
                                            value_236 = value_235.get()
                                            value_237 = (value_236._fields[1].get() if value_236._addressed & (1 << 1) else value_236._fields[1])
                                            value_238 = local_t2p_l5000_4b60499d75_129.get()
                                            if value_238 is None:
                                                raise PortableFault(1, None)
                                            value_239 = value_238.get()
                                            value_240 = local_t2p_l5006_6928824cb9_190
                                            value_241 = local_t2p_l5000_4b60499d75_129.get()
                                            if value_241 is None:
                                                raise PortableFault(1, None)
                                            value_242 = value_241.get()
                                            value_243 = len(value_242.cells)
                                            value_244 = int(value_243) & ((1 << 64) - 1)
                                            value_245 = float(value_244)
                                            if value_245 == 0.0:
                                                value_246 = float('nan')
                                            else:
                                                try:
                                                    value_246 = math.fmod(value_240, value_245)
                                                except ValueError:
                                                    value_246 = float('nan')
                                            value_247 = value_246
                                            if math.isnan(value_247):
                                                value_247 = 0
                                            elif math.isinf(value_247):
                                                value_247 = ((1 << 64) - 1) if value_247 > 0 else 0
                                            else:
                                                value_247 = int(value_247)
                                            value_248 = int(value_247) & ((1 << 64) - 1)
                                            if value_248 < 0 or value_248 >= len(value_239.cells):
                                                raise PortableFault(1, None)
                                            value_249 = value_239.cells[value_248].get()
                                            if value_249 is None:
                                                raise PortableFault(1, None)
                                            value_250 = value_249.get()
                                            value_251 = (value_250._fields[2].get() if value_250._addressed & (1 << 2) else value_250._fields[2])
                                            value_252 = local_t2p_l5001_df877f9226_141.get()
                                            if value_252 is None:
                                                raise PortableFault(1, None)
                                            value_253 = value_252.get()
                                            value_254 = local_t2p_l5006_6928824cb9_190
                                            value_255 = local_t2p_l5001_df877f9226_141.get()
                                            if value_255 is None:
                                                raise PortableFault(1, None)
                                            value_256 = value_255.get()
                                            value_257 = len(value_256.cells)
                                            value_258 = int(value_257) & ((1 << 64) - 1)
                                            value_259 = float(value_258)
                                            if value_259 == 0.0:
                                                value_260 = float('nan')
                                            else:
                                                try:
                                                    value_260 = math.fmod(value_254, value_259)
                                                except ValueError:
                                                    value_260 = float('nan')
                                            value_261 = value_260
                                            if math.isnan(value_261):
                                                value_261 = 0
                                            elif math.isinf(value_261):
                                                value_261 = ((1 << 64) - 1) if value_261 > 0 else 0
                                            else:
                                                value_261 = int(value_261)
                                            value_262 = int(value_261) & ((1 << 64) - 1)
                                            if value_262 < 0 or value_262 >= len(value_253.cells):
                                                raise PortableFault(1, None)
                                            value_263 = value_253.cells[value_262].get()
                                            if value_263 is None:
                                                raise PortableFault(1, None)
                                            value_264 = value_263.get()
                                            value_265 = (value_264._fields[3].get() if value_264._addressed & (1 << 3) else value_264._fields[3])
                                            value_266 = local_t2p_l5002_d499ec5f53_153.get()
                                            if value_266 is None:
                                                raise PortableFault(1, None)
                                            value_267 = value_266.get()
                                            value_268 = local_t2p_l5006_6928824cb9_190
                                            value_269 = local_t2p_l5002_d499ec5f53_153.get()
                                            if value_269 is None:
                                                raise PortableFault(1, None)
                                            value_270 = value_269.get()
                                            value_271 = len(value_270.cells)
                                            value_272 = int(value_271) & ((1 << 64) - 1)
                                            value_273 = float(value_272)
                                            if value_273 == 0.0:
                                                value_274 = float('nan')
                                            else:
                                                try:
                                                    value_274 = math.fmod(value_268, value_273)
                                                except ValueError:
                                                    value_274 = float('nan')
                                            value_275 = value_274
                                            if math.isnan(value_275):
                                                value_275 = 0
                                            elif math.isinf(value_275):
                                                value_275 = ((1 << 64) - 1) if value_275 > 0 else 0
                                            else:
                                                value_275 = int(value_275)
                                            value_276 = int(value_275) & ((1 << 64) - 1)
                                            if value_276 < 0 or value_276 >= len(value_267.cells):
                                                raise PortableFault(1, None)
                                            value_277 = value_267.cells[value_276].get()
                                            if value_277 is None:
                                                raise PortableFault(1, None)
                                            value_278 = value_277.get()
                                            value_279 = (value_278._fields[4].get() if value_278._addressed & (1 << 4) else value_278._fields[4])
                                            value_280 = local_t2p_l5003_fab849d378_165.get()
                                            if value_280 is None:
                                                raise PortableFault(1, None)
                                            value_281 = value_280.get()
                                            value_282 = local_t2p_l5006_6928824cb9_190
                                            value_283 = local_t2p_l5003_fab849d378_165.get()
                                            if value_283 is None:
                                                raise PortableFault(1, None)
                                            value_284 = value_283.get()
                                            value_285 = len(value_284.cells)
                                            value_286 = int(value_285) & ((1 << 64) - 1)
                                            value_287 = float(value_286)
                                            if value_287 == 0.0:
                                                value_288 = float('nan')
                                            else:
                                                try:
                                                    value_288 = math.fmod(value_282, value_287)
                                                except ValueError:
                                                    value_288 = float('nan')
                                            value_289 = value_288
                                            if math.isnan(value_289):
                                                value_289 = 0
                                            elif math.isinf(value_289):
                                                value_289 = ((1 << 64) - 1) if value_289 > 0 else 0
                                            else:
                                                value_289 = int(value_289)
                                            value_290 = int(value_289) & ((1 << 64) - 1)
                                            if value_290 < 0 or value_290 >= len(value_281.cells):
                                                raise PortableFault(1, None)
                                            value_291 = value_281.cells[value_290].get()
                                            if value_291 is None:
                                                raise PortableFault(1, None)
                                            value_292 = value_291.get()
                                            value_293 = (value_292._fields[5].get() if value_292._addressed & (1 << 5) else value_292._fields[5])
                                            value_294 = local_t2p_l5004_4ebd239472_177.get()
                                            if value_294 is None:
                                                raise PortableFault(1, None)
                                            value_295 = value_294.get()
                                            value_296 = local_t2p_l5006_6928824cb9_190
                                            value_297 = local_t2p_l5004_4ebd239472_177.get()
                                            if value_297 is None:
                                                raise PortableFault(1, None)
                                            value_298 = value_297.get()
                                            value_299 = len(value_298.cells)
                                            value_300 = int(value_299) & ((1 << 64) - 1)
                                            value_301 = float(value_300)
                                            if value_301 == 0.0:
                                                value_302 = float('nan')
                                            else:
                                                try:
                                                    value_302 = math.fmod(value_296, value_301)
                                                except ValueError:
                                                    value_302 = float('nan')
                                            value_303 = value_302
                                            if math.isnan(value_303):
                                                value_303 = 0
                                            elif math.isinf(value_303):
                                                value_303 = ((1 << 64) - 1) if value_303 > 0 else 0
                                            else:
                                                value_303 = int(value_303)
                                            value_304 = int(value_303) & ((1 << 64) - 1)
                                            if value_304 < 0 or value_304 >= len(value_295.cells):
                                                raise PortableFault(1, None)
                                            value_305 = value_295.cells[value_304].get()
                                            if value_305 is None:
                                                raise PortableFault(1, None)
                                            value_306 = value_305.get()
                                            value_307 = (value_306._fields[6].get() if value_306._addressed & (1 << 6) else value_306._fields[6])
                                            value_308 = local_t2p_l5005_823c40f64e_189.get()
                                            if value_308 is None:
                                                raise PortableFault(1, None)
                                            value_309 = value_308.get()
                                            value_310 = local_t2p_l5006_6928824cb9_190
                                            value_311 = local_t2p_l5005_823c40f64e_189.get()
                                            if value_311 is None:
                                                raise PortableFault(1, None)
                                            value_312 = value_311.get()
                                            value_313 = len(value_312.cells)
                                            value_314 = int(value_313) & ((1 << 64) - 1)
                                            value_315 = float(value_314)
                                            if value_315 == 0.0:
                                                value_316 = float('nan')
                                            else:
                                                try:
                                                    value_316 = math.fmod(value_310, value_315)
                                                except ValueError:
                                                    value_316 = float('nan')
                                            value_317 = value_316
                                            if math.isnan(value_317):
                                                value_317 = 0
                                            elif math.isinf(value_317):
                                                value_317 = ((1 << 64) - 1) if value_317 > 0 else 0
                                            else:
                                                value_317 = int(value_317)
                                            value_318 = int(value_317) & ((1 << 64) - 1)
                                            if value_318 < 0 or value_318 >= len(value_309.cells):
                                                raise PortableFault(1, None)
                                            value_319 = value_309.cells[value_318].get()
                                            if value_319 is None:
                                                raise PortableFault(1, None)
                                            value_320 = value_319.get()
                                            value_321 = (value_320._fields[7].get() if value_320._addressed & (1 << 7) else value_320._fields[7])
                                            value_322 = unit_2a43c07b2c6b.Type_t2p_rt_css_animation_values_ts_CssAnimat_de6fc25680(value_223, value_237, value_251, value_265, value_279, value_293, value_307, value_321)
                                            local_t2p_l5009_ad4d669024_322 = _roots.bind(_Cell(value_322))
                                        finally:
                                            _roots.heap.poll()
                                        value_324 = _roots.keep(local_t2p_l5009_ad4d669024_322)
                                        value_325 = _roots.keep(value_324)
                                    local_t2p_l5010_0cf52266be_325 = _roots.bind(_Cell(value_325))
                                with _roots.heap.statement_context:
                                    value_327 = local_t2p_l4995_e2fd13509d_8.get()
                                    _roots.operands[-1].append(value_327)
                                    if value_327 is None:
                                        raise PortableFault(1, None)
                                    value_328 = value_327.get()
                                    _roots.operands[-1].append(value_328)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_329 = local_t2p_l5010_0cf52266be_325.get()
                                            value_330 = local_t2p_l5008_55e0f246c4_218
                                            value_331 = local_t2p_l5006_6928824cb9_190
                                            value_332 = Type_t2p_rt_css_animation_style_ts_CssAnimati_994dd181ed(value_329, value_330, value_331)
                                            local_t2p_l5011_2b5bc73e3e_332 = _roots.bind(_Cell(value_332))
                                        finally:
                                            _roots.heap.poll()
                                        value_334 = _roots.keep(local_t2p_l5011_2b5bc73e3e_332)
                                        value_335 = _roots.keep(value_334)
                                    value_336 = _roots.keep(value_328.capacity)
                                    try:
                                        value_328.cells.append(_Cell(value_335))
                                        value_337 = _roots.keep(len(value_328.cells))
                                        value_328.capacity = value_336 if value_337 <= value_336 else max(value_337, max(1, value_336 * 2))
                                        if value_328.capacity != value_336:
                                            value_328.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_338 = local_t2p_l5006_6928824cb9_190
                                value_339 = value_338 + 1.0
                                local_t2p_l5006_6928824cb9_190 = value_339
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_340 = local_t2p_l4995_e2fd13509d_8.get()
                _roots.operands[0].append(value_340)
                return value_340
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
