# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_web.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_web.runtime import _values as _storage
class Type_t2p_rt_browser_document_owner_ts_JsBrows_f929129fb3(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s4a7342726f77736572446f63756d656e744f776e65725f33303933"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12, field13, field14, field15, field16]
        self._addressed = 0

    @property
    def _slot_window_44ff7b02c8(self):
        return self._cell(0)

    @property
    def _slot_dom_7e6e9877ff(self):
        return self._cell(1)

    @property
    def _slot_document_43cc23fa52(self):
        return self._cell(2)

    @property
    def _slot_events_862417b9e7(self):
        return self._cell(3)

    @property
    def _slot_errors_be4bd56772(self):
        return self._cell(4)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(5)

    @property
    def _slot_media_721c9525ad(self):
        return self._cell(6)

    @property
    def _slot_images_21b2eed1e3(self):
        return self._cell(7)

    @property
    def _slot_inputs_32381523e6(self):
        return self._cell(8)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(9)

    @property
    def _slot_focus_c51faa1485(self):
        return self._cell(10)

    @property
    def _slot_animations_50771dcd8d(self):
        return self._cell(11)

    @property
    def _slot_css_36e64f19f5(self):
        return self._cell(12)

    @property
    def _slot_tasks_085154084c(self):
        return self._cell(13)

    @property
    def _slot_resize_acd532d891(self):
        return self._cell(14)

    @property
    def _slot_geometry_8148b7fefa(self):
        return self._cell(15)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(16)

class Type_t2p_rt_browser_document_owner_ts_Registr_2a36a9c3a8(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s526567697374726174696f6e5f3132363833"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_root_4813494d13(self):
        return self._cell(0)

    @property
    def _slot_subtree_0a0369a8dc(self):
        return self._cell(1)

    @property
    def _slot_children_10910087de(self):
        return self._cell(2)

    @property
    def _slot_attributes_f1b4db36f9(self):
        return self._cell(3)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(4)

    @property
    def _slot_oldAttribute_ba23e00e5d(self):
        return self._cell(5)

    @property
    def _slot_oldText_651d128bfe(self):
        return self._cell(6)

    @property
    def _slot_filtered_13a30363eb(self):
        return self._cell(7)

    @property
    def _slot_filter_dfc3376b82(self):
        return self._cell(8)

    @property
    def _slot_detached_88e34e4cdb(self):
        return self._cell(9)

class Type_t2p_rt_browser_document_owner_ts_Observe_99b8f16b6b(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s4f627365727665725f3132383737"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

    @property
    def _slot_watches_e884d6537d(self):
        return self._cell(2)

    @property
    def _slot_records_a94e7bcfcb(self):
        return self._cell(3)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(4)

class Type_t2p_rt_browser_document_owner_ts_RecordD_919191f4a4(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s5265636f7264446174615f3132393836"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_change_12ea12eace(self):
        return self._cell(0)

    @property
    def _slot_added_279b8a60f4(self):
        return self._cell(1)

    @property
    def _slot_removed_e1f79758cc(self):
        return self._cell(2)

    @property
    def _slot_old_cba06b5736(self):
        return self._cell(3)

class Type_t2p_rt_browser_document_owner_ts_ResizeW_6e89ef9acb(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s526573697a6557617463685f3231363030"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_index_1bc04b5291(self):
        return self._cell(0)

    @property
    def _slot_box_26f8567f25(self):
        return self._cell(1)

    @property
    def _slot_width_dec0f004ea(self):
        return self._cell(2)

    @property
    def _slot_height_39e0f5efdc(self):
        return self._cell(3)

class Type_t2p_rt_browser_document_owner_ts_ResizeS_62a72cead4(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s526573697a65537562736372697074696f6e5f3231363735"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(0)

    @property
    def _slot_callback_f2579d9769(self):
        return self._cell(1)

    @property
    def _slot_targets_26cafb9400(self):
        return self._cell(2)

class Type_t2p_rt_browser_document_owner_ts_JsBrows_1d668c1e09(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s4a7342726f77736572526573697a655f3231373636"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_subscriptions_9cac91c1f5(self):
        return self._cell(0)

    @property
    def _slot_entry_923fe53966(self):
        return self._cell(1)

    @property
    def _slot_retire_9588c4b2e8(self):
        return self._cell(2)

class Type_t2p_rt_browser_document_owner_ts_JsBrows_d6172120d3(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s4a7342726f7773657247656f6d657472795f3236343337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_beforeLayout_38ac730fc0(self):
        return self._cell(0)

    @property
    def _slot_measure_1501661682(self):
        return self._cell(1)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(2)

    @property
    def _slot_scroll_e16a9d4d1c(self):
        return self._cell(3)

    @property
    def _slot_pending_62a2fed3d6(self):
        return self._cell(4)

    @property
    def _slot_rect_0a473ebefc(self):
        return self._cell(5)

class Type_t2p_rt_browser_document_owner_ts_RectDat_a74d930364(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s52656374446174615f3236373437"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_mutable_1da805f3d0(self):
        return self._cell(0)

    @property
    def _slot_values_89445ea08b(self):
        return self._cell(1)

class Type_t2p_rt_browser_document_owner_ts_ResizeD_6aa23cf080(_RecordFields):
    "Source record: t2p_u7432705f72745f62726f777365725f646f63756d656e745f6f776e65725f7473_s526573697a6544656c69766572795f3336393631"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_observer_e41f1d8347(self):
        return self._cell(0)

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(1)
