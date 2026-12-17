import steammessages_pb2 as _steammessages_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EGCBaseMsg(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_EMsgGCSystemMessage: _ClassVar[EGCBaseMsg]
    k_EMsgGCReplicateConVars: _ClassVar[EGCBaseMsg]
    k_EMsgGCConVarUpdated: _ClassVar[EGCBaseMsg]
    k_EMsgGCInQueue: _ClassVar[EGCBaseMsg]
    k_EMsgGCInviteToParty: _ClassVar[EGCBaseMsg]
    k_EMsgGCInvitationCreated: _ClassVar[EGCBaseMsg]
    k_EMsgGCPartyInviteResponse: _ClassVar[EGCBaseMsg]
    k_EMsgGCKickFromParty: _ClassVar[EGCBaseMsg]
    k_EMsgGCLeaveParty: _ClassVar[EGCBaseMsg]
    k_EMsgGCServerAvailable: _ClassVar[EGCBaseMsg]
    k_EMsgGCClientConnectToServer: _ClassVar[EGCBaseMsg]
    k_EMsgGCGameServerInfo: _ClassVar[EGCBaseMsg]
    k_EMsgGCError: _ClassVar[EGCBaseMsg]
    k_EMsgGCReplay_UploadedToYouTube: _ClassVar[EGCBaseMsg]
    k_EMsgGCLANServerAvailable: _ClassVar[EGCBaseMsg]

class EGCBaseProtoObjectTypes(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_EProtoObjectPartyInvite: _ClassVar[EGCBaseProtoObjectTypes]
    k_EProtoObjectLobbyInvite: _ClassVar[EGCBaseProtoObjectTypes]

class GC_BannedWordType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GC_BANNED_WORD_DISABLE_WORD: _ClassVar[GC_BannedWordType]
    GC_BANNED_WORD_ENABLE_WORD: _ClassVar[GC_BannedWordType]
k_EMsgGCSystemMessage: EGCBaseMsg
k_EMsgGCReplicateConVars: EGCBaseMsg
k_EMsgGCConVarUpdated: EGCBaseMsg
k_EMsgGCInQueue: EGCBaseMsg
k_EMsgGCInviteToParty: EGCBaseMsg
k_EMsgGCInvitationCreated: EGCBaseMsg
k_EMsgGCPartyInviteResponse: EGCBaseMsg
k_EMsgGCKickFromParty: EGCBaseMsg
k_EMsgGCLeaveParty: EGCBaseMsg
k_EMsgGCServerAvailable: EGCBaseMsg
k_EMsgGCClientConnectToServer: EGCBaseMsg
k_EMsgGCGameServerInfo: EGCBaseMsg
k_EMsgGCError: EGCBaseMsg
k_EMsgGCReplay_UploadedToYouTube: EGCBaseMsg
k_EMsgGCLANServerAvailable: EGCBaseMsg
k_EProtoObjectPartyInvite: EGCBaseProtoObjectTypes
k_EProtoObjectLobbyInvite: EGCBaseProtoObjectTypes
GC_BANNED_WORD_DISABLE_WORD: GC_BannedWordType
GC_BANNED_WORD_ENABLE_WORD: GC_BannedWordType

class CGCStorePurchaseInit_LineItem(_message.Message):
    __slots__ = ("item_def_id", "quantity", "cost_in_local_currency", "purchase_type", "supplemental_data")
    ITEM_DEF_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    COST_IN_LOCAL_CURRENCY_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_TYPE_FIELD_NUMBER: _ClassVar[int]
    SUPPLEMENTAL_DATA_FIELD_NUMBER: _ClassVar[int]
    item_def_id: int
    quantity: int
    cost_in_local_currency: int
    purchase_type: int
    supplemental_data: int
    def __init__(self, item_def_id: _Optional[int] = ..., quantity: _Optional[int] = ..., cost_in_local_currency: _Optional[int] = ..., purchase_type: _Optional[int] = ..., supplemental_data: _Optional[int] = ...) -> None: ...

class CMsgGCStorePurchaseInit(_message.Message):
    __slots__ = ("country", "language", "currency", "line_items")
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    country: str
    language: int
    currency: int
    line_items: _containers.RepeatedCompositeFieldContainer[CGCStorePurchaseInit_LineItem]
    def __init__(self, country: _Optional[str] = ..., language: _Optional[int] = ..., currency: _Optional[int] = ..., line_items: _Optional[_Iterable[_Union[CGCStorePurchaseInit_LineItem, _Mapping]]] = ...) -> None: ...

class CMsgGCStorePurchaseInitResponse(_message.Message):
    __slots__ = ("result", "txn_id", "url", "item_ids")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    TXN_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    ITEM_IDS_FIELD_NUMBER: _ClassVar[int]
    result: int
    txn_id: int
    url: str
    item_ids: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, result: _Optional[int] = ..., txn_id: _Optional[int] = ..., url: _Optional[str] = ..., item_ids: _Optional[_Iterable[int]] = ...) -> None: ...

class CSOPartyInvite(_message.Message):
    __slots__ = ("group_id", "sender_id", "sender_name")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    SENDER_ID_FIELD_NUMBER: _ClassVar[int]
    SENDER_NAME_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    sender_id: int
    sender_name: str
    def __init__(self, group_id: _Optional[int] = ..., sender_id: _Optional[int] = ..., sender_name: _Optional[str] = ...) -> None: ...

class CSOLobbyInvite(_message.Message):
    __slots__ = ("group_id", "sender_id", "sender_name")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    SENDER_ID_FIELD_NUMBER: _ClassVar[int]
    SENDER_NAME_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    sender_id: int
    sender_name: str
    def __init__(self, group_id: _Optional[int] = ..., sender_id: _Optional[int] = ..., sender_name: _Optional[str] = ...) -> None: ...

class CMsgSystemBroadcast(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: str
    def __init__(self, message: _Optional[str] = ...) -> None: ...

class CMsgInviteToParty(_message.Message):
    __slots__ = ("steam_id", "client_version", "team_invite")
    STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    CLIENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    TEAM_INVITE_FIELD_NUMBER: _ClassVar[int]
    steam_id: int
    client_version: int
    team_invite: int
    def __init__(self, steam_id: _Optional[int] = ..., client_version: _Optional[int] = ..., team_invite: _Optional[int] = ...) -> None: ...

class CMsgInvitationCreated(_message.Message):
    __slots__ = ("group_id", "steam_id")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    steam_id: int
    def __init__(self, group_id: _Optional[int] = ..., steam_id: _Optional[int] = ...) -> None: ...

class CMsgPartyInviteResponse(_message.Message):
    __slots__ = ("party_id", "accept", "client_version", "team_invite")
    PARTY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCEPT_FIELD_NUMBER: _ClassVar[int]
    CLIENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    TEAM_INVITE_FIELD_NUMBER: _ClassVar[int]
    party_id: int
    accept: bool
    client_version: int
    team_invite: int
    def __init__(self, party_id: _Optional[int] = ..., accept: _Optional[bool] = ..., client_version: _Optional[int] = ..., team_invite: _Optional[int] = ...) -> None: ...

class CMsgKickFromParty(_message.Message):
    __slots__ = ("steam_id",)
    STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    steam_id: int
    def __init__(self, steam_id: _Optional[int] = ...) -> None: ...

class CMsgLeaveParty(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CMsgServerAvailable(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CMsgLANServerAvailable(_message.Message):
    __slots__ = ("lobby_id",)
    LOBBY_ID_FIELD_NUMBER: _ClassVar[int]
    lobby_id: int
    def __init__(self, lobby_id: _Optional[int] = ...) -> None: ...

class CSOEconGameAccountClient(_message.Message):
    __slots__ = ("additional_backpack_slots", "trade_ban_expiration", "bonus_xp_timestamp_refresh", "bonus_xp_usedflags", "elevated_state", "elevated_timestamp")
    ADDITIONAL_BACKPACK_SLOTS_FIELD_NUMBER: _ClassVar[int]
    TRADE_BAN_EXPIRATION_FIELD_NUMBER: _ClassVar[int]
    BONUS_XP_TIMESTAMP_REFRESH_FIELD_NUMBER: _ClassVar[int]
    BONUS_XP_USEDFLAGS_FIELD_NUMBER: _ClassVar[int]
    ELEVATED_STATE_FIELD_NUMBER: _ClassVar[int]
    ELEVATED_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    additional_backpack_slots: int
    trade_ban_expiration: int
    bonus_xp_timestamp_refresh: int
    bonus_xp_usedflags: int
    elevated_state: int
    elevated_timestamp: int
    def __init__(self, additional_backpack_slots: _Optional[int] = ..., trade_ban_expiration: _Optional[int] = ..., bonus_xp_timestamp_refresh: _Optional[int] = ..., bonus_xp_usedflags: _Optional[int] = ..., elevated_state: _Optional[int] = ..., elevated_timestamp: _Optional[int] = ...) -> None: ...

class CSOItemCriteriaCondition(_message.Message):
    __slots__ = ("op", "field", "required", "float_value", "string_value")
    OP_FIELD_NUMBER: _ClassVar[int]
    FIELD_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_FIELD_NUMBER: _ClassVar[int]
    FLOAT_VALUE_FIELD_NUMBER: _ClassVar[int]
    STRING_VALUE_FIELD_NUMBER: _ClassVar[int]
    op: int
    field: str
    required: bool
    float_value: float
    string_value: str
    def __init__(self, op: _Optional[int] = ..., field: _Optional[str] = ..., required: _Optional[bool] = ..., float_value: _Optional[float] = ..., string_value: _Optional[str] = ...) -> None: ...

class CSOItemCriteria(_message.Message):
    __slots__ = ("item_level", "item_quality", "item_level_set", "item_quality_set", "initial_inventory", "initial_quantity", "ignore_enabled_flag", "conditions", "item_rarity", "item_rarity_set", "recent_only")
    ITEM_LEVEL_FIELD_NUMBER: _ClassVar[int]
    ITEM_QUALITY_FIELD_NUMBER: _ClassVar[int]
    ITEM_LEVEL_SET_FIELD_NUMBER: _ClassVar[int]
    ITEM_QUALITY_SET_FIELD_NUMBER: _ClassVar[int]
    INITIAL_INVENTORY_FIELD_NUMBER: _ClassVar[int]
    INITIAL_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    IGNORE_ENABLED_FLAG_FIELD_NUMBER: _ClassVar[int]
    CONDITIONS_FIELD_NUMBER: _ClassVar[int]
    ITEM_RARITY_FIELD_NUMBER: _ClassVar[int]
    ITEM_RARITY_SET_FIELD_NUMBER: _ClassVar[int]
    RECENT_ONLY_FIELD_NUMBER: _ClassVar[int]
    item_level: int
    item_quality: int
    item_level_set: bool
    item_quality_set: bool
    initial_inventory: int
    initial_quantity: int
    ignore_enabled_flag: bool
    conditions: _containers.RepeatedCompositeFieldContainer[CSOItemCriteriaCondition]
    item_rarity: int
    item_rarity_set: bool
    recent_only: bool
    def __init__(self, item_level: _Optional[int] = ..., item_quality: _Optional[int] = ..., item_level_set: _Optional[bool] = ..., item_quality_set: _Optional[bool] = ..., initial_inventory: _Optional[int] = ..., initial_quantity: _Optional[int] = ..., ignore_enabled_flag: _Optional[bool] = ..., conditions: _Optional[_Iterable[_Union[CSOItemCriteriaCondition, _Mapping]]] = ..., item_rarity: _Optional[int] = ..., item_rarity_set: _Optional[bool] = ..., recent_only: _Optional[bool] = ...) -> None: ...

class CSOItemRecipe(_message.Message):
    __slots__ = ("def_index", "name", "n_a", "desc_inputs", "desc_outputs", "di_a", "di_b", "di_c", "do_a", "do_b", "do_c", "requires_all_same_class", "requires_all_same_slot", "class_usage_for_output", "slot_usage_for_output", "set_for_output", "input_items_criteria", "output_items_criteria", "input_item_dupe_counts")
    DEF_INDEX_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    N_A_FIELD_NUMBER: _ClassVar[int]
    DESC_INPUTS_FIELD_NUMBER: _ClassVar[int]
    DESC_OUTPUTS_FIELD_NUMBER: _ClassVar[int]
    DI_A_FIELD_NUMBER: _ClassVar[int]
    DI_B_FIELD_NUMBER: _ClassVar[int]
    DI_C_FIELD_NUMBER: _ClassVar[int]
    DO_A_FIELD_NUMBER: _ClassVar[int]
    DO_B_FIELD_NUMBER: _ClassVar[int]
    DO_C_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ALL_SAME_CLASS_FIELD_NUMBER: _ClassVar[int]
    REQUIRES_ALL_SAME_SLOT_FIELD_NUMBER: _ClassVar[int]
    CLASS_USAGE_FOR_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    SLOT_USAGE_FOR_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    SET_FOR_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    INPUT_ITEMS_CRITERIA_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_ITEMS_CRITERIA_FIELD_NUMBER: _ClassVar[int]
    INPUT_ITEM_DUPE_COUNTS_FIELD_NUMBER: _ClassVar[int]
    def_index: int
    name: str
    n_a: str
    desc_inputs: str
    desc_outputs: str
    di_a: str
    di_b: str
    di_c: str
    do_a: str
    do_b: str
    do_c: str
    requires_all_same_class: bool
    requires_all_same_slot: bool
    class_usage_for_output: int
    slot_usage_for_output: int
    set_for_output: int
    input_items_criteria: _containers.RepeatedCompositeFieldContainer[CSOItemCriteria]
    output_items_criteria: _containers.RepeatedCompositeFieldContainer[CSOItemCriteria]
    input_item_dupe_counts: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, def_index: _Optional[int] = ..., name: _Optional[str] = ..., n_a: _Optional[str] = ..., desc_inputs: _Optional[str] = ..., desc_outputs: _Optional[str] = ..., di_a: _Optional[str] = ..., di_b: _Optional[str] = ..., di_c: _Optional[str] = ..., do_a: _Optional[str] = ..., do_b: _Optional[str] = ..., do_c: _Optional[str] = ..., requires_all_same_class: _Optional[bool] = ..., requires_all_same_slot: _Optional[bool] = ..., class_usage_for_output: _Optional[int] = ..., slot_usage_for_output: _Optional[int] = ..., set_for_output: _Optional[int] = ..., input_items_criteria: _Optional[_Iterable[_Union[CSOItemCriteria, _Mapping]]] = ..., output_items_criteria: _Optional[_Iterable[_Union[CSOItemCriteria, _Mapping]]] = ..., input_item_dupe_counts: _Optional[_Iterable[int]] = ...) -> None: ...

class CMsgDevNewItemRequest(_message.Message):
    __slots__ = ("receiver", "criteria")
    RECEIVER_FIELD_NUMBER: _ClassVar[int]
    CRITERIA_FIELD_NUMBER: _ClassVar[int]
    receiver: int
    criteria: CSOItemCriteria
    def __init__(self, receiver: _Optional[int] = ..., criteria: _Optional[_Union[CSOItemCriteria, _Mapping]] = ...) -> None: ...

class CMsgIncrementKillCountAttribute(_message.Message):
    __slots__ = ("killer_account_id", "victim_account_id", "item_id", "event_type", "amount")
    KILLER_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    VICTIM_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    killer_account_id: int
    victim_account_id: int
    item_id: int
    event_type: int
    amount: int
    def __init__(self, killer_account_id: _Optional[int] = ..., victim_account_id: _Optional[int] = ..., item_id: _Optional[int] = ..., event_type: _Optional[int] = ..., amount: _Optional[int] = ...) -> None: ...

class CMsgApplySticker(_message.Message):
    __slots__ = ("sticker_item_id", "item_item_id", "sticker_slot", "baseitem_defidx", "sticker_wear", "sticker_rotation", "sticker_scale", "sticker_offset_x", "sticker_offset_y", "sticker_offset_z", "sticker_wear_target")
    STICKER_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    STICKER_SLOT_FIELD_NUMBER: _ClassVar[int]
    BASEITEM_DEFIDX_FIELD_NUMBER: _ClassVar[int]
    STICKER_WEAR_FIELD_NUMBER: _ClassVar[int]
    STICKER_ROTATION_FIELD_NUMBER: _ClassVar[int]
    STICKER_SCALE_FIELD_NUMBER: _ClassVar[int]
    STICKER_OFFSET_X_FIELD_NUMBER: _ClassVar[int]
    STICKER_OFFSET_Y_FIELD_NUMBER: _ClassVar[int]
    STICKER_OFFSET_Z_FIELD_NUMBER: _ClassVar[int]
    STICKER_WEAR_TARGET_FIELD_NUMBER: _ClassVar[int]
    sticker_item_id: int
    item_item_id: int
    sticker_slot: int
    baseitem_defidx: int
    sticker_wear: float
    sticker_rotation: float
    sticker_scale: float
    sticker_offset_x: float
    sticker_offset_y: float
    sticker_offset_z: float
    sticker_wear_target: float
    def __init__(self, sticker_item_id: _Optional[int] = ..., item_item_id: _Optional[int] = ..., sticker_slot: _Optional[int] = ..., baseitem_defidx: _Optional[int] = ..., sticker_wear: _Optional[float] = ..., sticker_rotation: _Optional[float] = ..., sticker_scale: _Optional[float] = ..., sticker_offset_x: _Optional[float] = ..., sticker_offset_y: _Optional[float] = ..., sticker_offset_z: _Optional[float] = ..., sticker_wear_target: _Optional[float] = ...) -> None: ...

class CMsgModifyItemAttribute(_message.Message):
    __slots__ = ("item_id", "attr_defidx", "attr_value")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ATTR_DEFIDX_FIELD_NUMBER: _ClassVar[int]
    ATTR_VALUE_FIELD_NUMBER: _ClassVar[int]
    item_id: int
    attr_defidx: int
    attr_value: int
    def __init__(self, item_id: _Optional[int] = ..., attr_defidx: _Optional[int] = ..., attr_value: _Optional[int] = ...) -> None: ...

class CMsgApplyStatTrakSwap(_message.Message):
    __slots__ = ("tool_item_id", "item_1_item_id", "item_2_item_id")
    TOOL_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_1_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_2_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    tool_item_id: int
    item_1_item_id: int
    item_2_item_id: int
    def __init__(self, tool_item_id: _Optional[int] = ..., item_1_item_id: _Optional[int] = ..., item_2_item_id: _Optional[int] = ...) -> None: ...

class CSOEconItemAttribute(_message.Message):
    __slots__ = ("def_index", "value", "value_bytes")
    DEF_INDEX_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_BYTES_FIELD_NUMBER: _ClassVar[int]
    def_index: int
    value: int
    value_bytes: bytes
    def __init__(self, def_index: _Optional[int] = ..., value: _Optional[int] = ..., value_bytes: _Optional[bytes] = ...) -> None: ...

class CSOEconItemEquipped(_message.Message):
    __slots__ = ("new_class", "new_slot")
    NEW_CLASS_FIELD_NUMBER: _ClassVar[int]
    NEW_SLOT_FIELD_NUMBER: _ClassVar[int]
    new_class: int
    new_slot: int
    def __init__(self, new_class: _Optional[int] = ..., new_slot: _Optional[int] = ...) -> None: ...

class CSOEconItem(_message.Message):
    __slots__ = ("id", "account_id", "inventory", "def_index", "quantity", "level", "quality", "flags", "origin", "custom_name", "custom_desc", "attribute", "interior_item", "in_use", "style", "original_id", "equipped_state", "rarity")
    ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_FIELD_NUMBER: _ClassVar[int]
    DEF_INDEX_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_DESC_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTE_FIELD_NUMBER: _ClassVar[int]
    INTERIOR_ITEM_FIELD_NUMBER: _ClassVar[int]
    IN_USE_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    ORIGINAL_ID_FIELD_NUMBER: _ClassVar[int]
    EQUIPPED_STATE_FIELD_NUMBER: _ClassVar[int]
    RARITY_FIELD_NUMBER: _ClassVar[int]
    id: int
    account_id: int
    inventory: int
    def_index: int
    quantity: int
    level: int
    quality: int
    flags: int
    origin: int
    custom_name: str
    custom_desc: str
    attribute: _containers.RepeatedCompositeFieldContainer[CSOEconItemAttribute]
    interior_item: CSOEconItem
    in_use: bool
    style: int
    original_id: int
    equipped_state: _containers.RepeatedCompositeFieldContainer[CSOEconItemEquipped]
    rarity: int
    def __init__(self, id: _Optional[int] = ..., account_id: _Optional[int] = ..., inventory: _Optional[int] = ..., def_index: _Optional[int] = ..., quantity: _Optional[int] = ..., level: _Optional[int] = ..., quality: _Optional[int] = ..., flags: _Optional[int] = ..., origin: _Optional[int] = ..., custom_name: _Optional[str] = ..., custom_desc: _Optional[str] = ..., attribute: _Optional[_Iterable[_Union[CSOEconItemAttribute, _Mapping]]] = ..., interior_item: _Optional[_Union[CSOEconItem, _Mapping]] = ..., in_use: _Optional[bool] = ..., style: _Optional[int] = ..., original_id: _Optional[int] = ..., equipped_state: _Optional[_Iterable[_Union[CSOEconItemEquipped, _Mapping]]] = ..., rarity: _Optional[int] = ...) -> None: ...

class CMsgSortItems(_message.Message):
    __slots__ = ("sort_type",)
    SORT_TYPE_FIELD_NUMBER: _ClassVar[int]
    sort_type: int
    def __init__(self, sort_type: _Optional[int] = ...) -> None: ...

class CMsgDeleteItem(_message.Message):
    __slots__ = ("item_id",)
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    item_id: int
    def __init__(self, item_id: _Optional[int] = ...) -> None: ...

class CMsgModifyItemStringAttr(_message.Message):
    __slots__ = ("tool_item_id", "subject_item_id", "attr_def", "attr_value")
    TOOL_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ATTR_DEF_FIELD_NUMBER: _ClassVar[int]
    ATTR_VALUE_FIELD_NUMBER: _ClassVar[int]
    tool_item_id: int
    subject_item_id: int
    attr_def: int
    attr_value: str
    def __init__(self, tool_item_id: _Optional[int] = ..., subject_item_id: _Optional[int] = ..., attr_def: _Optional[int] = ..., attr_value: _Optional[str] = ...) -> None: ...

class CMsgCraftItemsRequest(_message.Message):
    __slots__ = ("recipe_def", "craft_items")
    RECIPE_DEF_FIELD_NUMBER: _ClassVar[int]
    CRAFT_ITEMS_FIELD_NUMBER: _ClassVar[int]
    recipe_def: int
    craft_items: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, recipe_def: _Optional[int] = ..., craft_items: _Optional[_Iterable[int]] = ...) -> None: ...

class CSOEconClaimCode(_message.Message):
    __slots__ = ("account_id", "code_type", "time_acquired", "code")
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    CODE_TYPE_FIELD_NUMBER: _ClassVar[int]
    TIME_ACQUIRED_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    account_id: int
    code_type: int
    time_acquired: int
    code: str
    def __init__(self, account_id: _Optional[int] = ..., code_type: _Optional[int] = ..., time_acquired: _Optional[int] = ..., code: _Optional[str] = ...) -> None: ...

class CMsgStoreGetUserData(_message.Message):
    __slots__ = ("price_sheet_version", "currency")
    PRICE_SHEET_VERSION_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    price_sheet_version: int
    currency: int
    def __init__(self, price_sheet_version: _Optional[int] = ..., currency: _Optional[int] = ...) -> None: ...

class CMsgStoreGetUserDataResponse(_message.Message):
    __slots__ = ("result", "currency_deprecated", "country_deprecated", "price_sheet_version", "price_sheet")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_DEPRECATED_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_DEPRECATED_FIELD_NUMBER: _ClassVar[int]
    PRICE_SHEET_VERSION_FIELD_NUMBER: _ClassVar[int]
    PRICE_SHEET_FIELD_NUMBER: _ClassVar[int]
    result: int
    currency_deprecated: int
    country_deprecated: str
    price_sheet_version: int
    price_sheet: bytes
    def __init__(self, result: _Optional[int] = ..., currency_deprecated: _Optional[int] = ..., country_deprecated: _Optional[str] = ..., price_sheet_version: _Optional[int] = ..., price_sheet: _Optional[bytes] = ...) -> None: ...

class CMsgVolatileContainerPricesheet(_message.Message):
    __slots__ = ("version", "entries")
    class Entry(_message.Message):
        __slots__ = ("key", "cost", "trend", "low", "high")
        KEY_FIELD_NUMBER: _ClassVar[int]
        COST_FIELD_NUMBER: _ClassVar[int]
        TREND_FIELD_NUMBER: _ClassVar[int]
        LOW_FIELD_NUMBER: _ClassVar[int]
        HIGH_FIELD_NUMBER: _ClassVar[int]
        key: int
        cost: int
        trend: int
        low: int
        high: int
        def __init__(self, key: _Optional[int] = ..., cost: _Optional[int] = ..., trend: _Optional[int] = ..., low: _Optional[int] = ..., high: _Optional[int] = ...) -> None: ...
    VERSION_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    version: int
    entries: _containers.RepeatedCompositeFieldContainer[CMsgVolatileContainerPricesheet.Entry]
    def __init__(self, version: _Optional[int] = ..., entries: _Optional[_Iterable[_Union[CMsgVolatileContainerPricesheet.Entry, _Mapping]]] = ...) -> None: ...

class CMsgUpdateItemSchema(_message.Message):
    __slots__ = ("items_game", "item_schema_version", "items_game_url")
    ITEMS_GAME_FIELD_NUMBER: _ClassVar[int]
    ITEM_SCHEMA_VERSION_FIELD_NUMBER: _ClassVar[int]
    ITEMS_GAME_URL_FIELD_NUMBER: _ClassVar[int]
    items_game: bytes
    item_schema_version: int
    items_game_url: str
    def __init__(self, items_game: _Optional[bytes] = ..., item_schema_version: _Optional[int] = ..., items_game_url: _Optional[str] = ...) -> None: ...

class CMsgGCError(_message.Message):
    __slots__ = ("error_text",)
    ERROR_TEXT_FIELD_NUMBER: _ClassVar[int]
    error_text: str
    def __init__(self, error_text: _Optional[str] = ...) -> None: ...

class CMsgRequestInventoryRefresh(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CMsgUseItem(_message.Message):
    __slots__ = ("item_id", "target_steam_id", "gift__potential_targets", "initiator_steam_id")
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    GIFT__POTENTIAL_TARGETS_FIELD_NUMBER: _ClassVar[int]
    INITIATOR_STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    item_id: int
    target_steam_id: int
    gift__potential_targets: _containers.RepeatedScalarFieldContainer[int]
    initiator_steam_id: int
    def __init__(self, item_id: _Optional[int] = ..., target_steam_id: _Optional[int] = ..., gift__potential_targets: _Optional[_Iterable[int]] = ..., initiator_steam_id: _Optional[int] = ...) -> None: ...

class CMsgReplayUploadedToYouTube(_message.Message):
    __slots__ = ("youtube_url", "youtube_account_name", "session_id")
    YOUTUBE_URL_FIELD_NUMBER: _ClassVar[int]
    YOUTUBE_ACCOUNT_NAME_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    youtube_url: str
    youtube_account_name: str
    session_id: int
    def __init__(self, youtube_url: _Optional[str] = ..., youtube_account_name: _Optional[str] = ..., session_id: _Optional[int] = ...) -> None: ...

class CMsgConsumableExhausted(_message.Message):
    __slots__ = ("item_def_id",)
    ITEM_DEF_ID_FIELD_NUMBER: _ClassVar[int]
    item_def_id: int
    def __init__(self, item_def_id: _Optional[int] = ...) -> None: ...

class CMsgItemAcknowledged__DEPRECATED(_message.Message):
    __slots__ = ("account_id", "inventory", "def_index", "quality", "rarity", "origin", "item_id")
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_FIELD_NUMBER: _ClassVar[int]
    DEF_INDEX_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    RARITY_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    account_id: int
    inventory: int
    def_index: int
    quality: int
    rarity: int
    origin: int
    item_id: int
    def __init__(self, account_id: _Optional[int] = ..., inventory: _Optional[int] = ..., def_index: _Optional[int] = ..., quality: _Optional[int] = ..., rarity: _Optional[int] = ..., origin: _Optional[int] = ..., item_id: _Optional[int] = ...) -> None: ...

class CMsgSetItemPositions(_message.Message):
    __slots__ = ("item_positions",)
    class ItemPosition(_message.Message):
        __slots__ = ("legacy_item_id", "position", "item_id")
        LEGACY_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
        POSITION_FIELD_NUMBER: _ClassVar[int]
        ITEM_ID_FIELD_NUMBER: _ClassVar[int]
        legacy_item_id: int
        position: int
        item_id: int
        def __init__(self, legacy_item_id: _Optional[int] = ..., position: _Optional[int] = ..., item_id: _Optional[int] = ...) -> None: ...
    ITEM_POSITIONS_FIELD_NUMBER: _ClassVar[int]
    item_positions: _containers.RepeatedCompositeFieldContainer[CMsgSetItemPositions.ItemPosition]
    def __init__(self, item_positions: _Optional[_Iterable[_Union[CMsgSetItemPositions.ItemPosition, _Mapping]]] = ...) -> None: ...

class CMsgGCReportAbuse(_message.Message):
    __slots__ = ("target_steam_id", "description", "gid", "abuse_type", "content_type", "target_game_server_ip", "target_game_server_port")
    TARGET_STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    GID_FIELD_NUMBER: _ClassVar[int]
    ABUSE_TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    TARGET_GAME_SERVER_IP_FIELD_NUMBER: _ClassVar[int]
    TARGET_GAME_SERVER_PORT_FIELD_NUMBER: _ClassVar[int]
    target_steam_id: int
    description: str
    gid: int
    abuse_type: int
    content_type: int
    target_game_server_ip: int
    target_game_server_port: int
    def __init__(self, target_steam_id: _Optional[int] = ..., description: _Optional[str] = ..., gid: _Optional[int] = ..., abuse_type: _Optional[int] = ..., content_type: _Optional[int] = ..., target_game_server_ip: _Optional[int] = ..., target_game_server_port: _Optional[int] = ...) -> None: ...

class CMsgGCReportAbuseResponse(_message.Message):
    __slots__ = ("target_steam_id", "result", "error_message")
    TARGET_STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    target_steam_id: int
    result: int
    error_message: str
    def __init__(self, target_steam_id: _Optional[int] = ..., result: _Optional[int] = ..., error_message: _Optional[str] = ...) -> None: ...

class CMsgGCNameItemNotification(_message.Message):
    __slots__ = ("player_steamid", "item_def_index", "item_name_custom")
    PLAYER_STEAMID_FIELD_NUMBER: _ClassVar[int]
    ITEM_DEF_INDEX_FIELD_NUMBER: _ClassVar[int]
    ITEM_NAME_CUSTOM_FIELD_NUMBER: _ClassVar[int]
    player_steamid: int
    item_def_index: int
    item_name_custom: str
    def __init__(self, player_steamid: _Optional[int] = ..., item_def_index: _Optional[int] = ..., item_name_custom: _Optional[str] = ...) -> None: ...

class CMsgGCShowItemsPickedUp(_message.Message):
    __slots__ = ("player_steamid",)
    PLAYER_STEAMID_FIELD_NUMBER: _ClassVar[int]
    player_steamid: int
    def __init__(self, player_steamid: _Optional[int] = ...) -> None: ...

class CMsgGCIncrementKillCountResponse(_message.Message):
    __slots__ = ("killer_account_id", "num_kills", "item_def", "level_type")
    KILLER_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    NUM_KILLS_FIELD_NUMBER: _ClassVar[int]
    ITEM_DEF_FIELD_NUMBER: _ClassVar[int]
    LEVEL_TYPE_FIELD_NUMBER: _ClassVar[int]
    killer_account_id: int
    num_kills: int
    item_def: int
    level_type: int
    def __init__(self, killer_account_id: _Optional[int] = ..., num_kills: _Optional[int] = ..., item_def: _Optional[int] = ..., level_type: _Optional[int] = ...) -> None: ...

class CSOEconItemDropRateBonus(_message.Message):
    __slots__ = ("account_id", "expiration_date", "bonus", "bonus_count", "item_id", "def_index")
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    BONUS_FIELD_NUMBER: _ClassVar[int]
    BONUS_COUNT_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    DEF_INDEX_FIELD_NUMBER: _ClassVar[int]
    account_id: int
    expiration_date: int
    bonus: float
    bonus_count: int
    item_id: int
    def_index: int
    def __init__(self, account_id: _Optional[int] = ..., expiration_date: _Optional[int] = ..., bonus: _Optional[float] = ..., bonus_count: _Optional[int] = ..., item_id: _Optional[int] = ..., def_index: _Optional[int] = ...) -> None: ...

class CSOEconItemLeagueViewPass(_message.Message):
    __slots__ = ("account_id", "league_id", "admin", "itemindex")
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    LEAGUE_ID_FIELD_NUMBER: _ClassVar[int]
    ADMIN_FIELD_NUMBER: _ClassVar[int]
    ITEMINDEX_FIELD_NUMBER: _ClassVar[int]
    account_id: int
    league_id: int
    admin: int
    itemindex: int
    def __init__(self, account_id: _Optional[int] = ..., league_id: _Optional[int] = ..., admin: _Optional[int] = ..., itemindex: _Optional[int] = ...) -> None: ...

class CSOEconItemEventTicket(_message.Message):
    __slots__ = ("account_id", "event_id", "item_id")
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    account_id: int
    event_id: int
    item_id: int
    def __init__(self, account_id: _Optional[int] = ..., event_id: _Optional[int] = ..., item_id: _Optional[int] = ...) -> None: ...

class CMsgGCStorePurchaseCancel(_message.Message):
    __slots__ = ("txn_id",)
    TXN_ID_FIELD_NUMBER: _ClassVar[int]
    txn_id: int
    def __init__(self, txn_id: _Optional[int] = ...) -> None: ...

class CMsgGCStorePurchaseCancelResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: int
    def __init__(self, result: _Optional[int] = ...) -> None: ...

class CMsgGCStorePurchaseFinalize(_message.Message):
    __slots__ = ("txn_id",)
    TXN_ID_FIELD_NUMBER: _ClassVar[int]
    txn_id: int
    def __init__(self, txn_id: _Optional[int] = ...) -> None: ...

class CMsgGCStorePurchaseFinalizeResponse(_message.Message):
    __slots__ = ("result", "item_ids")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    ITEM_IDS_FIELD_NUMBER: _ClassVar[int]
    result: int
    item_ids: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, result: _Optional[int] = ..., item_ids: _Optional[_Iterable[int]] = ...) -> None: ...

class CMsgGCBannedWordListRequest(_message.Message):
    __slots__ = ("ban_list_group_id", "word_id")
    BAN_LIST_GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    WORD_ID_FIELD_NUMBER: _ClassVar[int]
    ban_list_group_id: int
    word_id: int
    def __init__(self, ban_list_group_id: _Optional[int] = ..., word_id: _Optional[int] = ...) -> None: ...

class CMsgGCRequestAnnouncements(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CMsgGCRequestAnnouncementsResponse(_message.Message):
    __slots__ = ("announcement_title", "announcement", "nextmatch_title", "nextmatch")
    ANNOUNCEMENT_TITLE_FIELD_NUMBER: _ClassVar[int]
    ANNOUNCEMENT_FIELD_NUMBER: _ClassVar[int]
    NEXTMATCH_TITLE_FIELD_NUMBER: _ClassVar[int]
    NEXTMATCH_FIELD_NUMBER: _ClassVar[int]
    announcement_title: str
    announcement: str
    nextmatch_title: str
    nextmatch: str
    def __init__(self, announcement_title: _Optional[str] = ..., announcement: _Optional[str] = ..., nextmatch_title: _Optional[str] = ..., nextmatch: _Optional[str] = ...) -> None: ...

class CMsgGCBannedWord(_message.Message):
    __slots__ = ("word_id", "word_type", "word")
    WORD_ID_FIELD_NUMBER: _ClassVar[int]
    WORD_TYPE_FIELD_NUMBER: _ClassVar[int]
    WORD_FIELD_NUMBER: _ClassVar[int]
    word_id: int
    word_type: GC_BannedWordType
    word: str
    def __init__(self, word_id: _Optional[int] = ..., word_type: _Optional[_Union[GC_BannedWordType, str]] = ..., word: _Optional[str] = ...) -> None: ...

class CMsgGCBannedWordListResponse(_message.Message):
    __slots__ = ("ban_list_group_id", "word_list")
    BAN_LIST_GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    WORD_LIST_FIELD_NUMBER: _ClassVar[int]
    ban_list_group_id: int
    word_list: _containers.RepeatedCompositeFieldContainer[CMsgGCBannedWord]
    def __init__(self, ban_list_group_id: _Optional[int] = ..., word_list: _Optional[_Iterable[_Union[CMsgGCBannedWord, _Mapping]]] = ...) -> None: ...

class CMsgGCToGCBannedWordListBroadcast(_message.Message):
    __slots__ = ("broadcast",)
    BROADCAST_FIELD_NUMBER: _ClassVar[int]
    broadcast: CMsgGCBannedWordListResponse
    def __init__(self, broadcast: _Optional[_Union[CMsgGCBannedWordListResponse, _Mapping]] = ...) -> None: ...

class CMsgGCToGCBannedWordListUpdated(_message.Message):
    __slots__ = ("group_id",)
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    group_id: int
    def __init__(self, group_id: _Optional[int] = ...) -> None: ...

class CMsgGCToGCDirtySDOCache(_message.Message):
    __slots__ = ("sdo_type", "key_uint64")
    SDO_TYPE_FIELD_NUMBER: _ClassVar[int]
    KEY_UINT64_FIELD_NUMBER: _ClassVar[int]
    sdo_type: int
    key_uint64: int
    def __init__(self, sdo_type: _Optional[int] = ..., key_uint64: _Optional[int] = ...) -> None: ...

class CMsgGCToGCDirtyMultipleSDOCache(_message.Message):
    __slots__ = ("sdo_type", "key_uint64")
    SDO_TYPE_FIELD_NUMBER: _ClassVar[int]
    KEY_UINT64_FIELD_NUMBER: _ClassVar[int]
    sdo_type: int
    key_uint64: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, sdo_type: _Optional[int] = ..., key_uint64: _Optional[_Iterable[int]] = ...) -> None: ...

class CMsgSDONoMemcached(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CMsgGCToGCUpdateSQLKeyValue(_message.Message):
    __slots__ = ("key_name",)
    KEY_NAME_FIELD_NUMBER: _ClassVar[int]
    key_name: str
    def __init__(self, key_name: _Optional[str] = ...) -> None: ...

class CMsgGCToGCIsTrustedServer(_message.Message):
    __slots__ = ("steam_id",)
    STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    steam_id: int
    def __init__(self, steam_id: _Optional[int] = ...) -> None: ...

class CMsgGCToGCIsTrustedServerResponse(_message.Message):
    __slots__ = ("is_trusted",)
    IS_TRUSTED_FIELD_NUMBER: _ClassVar[int]
    is_trusted: bool
    def __init__(self, is_trusted: _Optional[bool] = ...) -> None: ...

class CMsgGCToGCBroadcastConsoleCommand(_message.Message):
    __slots__ = ("con_command",)
    CON_COMMAND_FIELD_NUMBER: _ClassVar[int]
    con_command: str
    def __init__(self, con_command: _Optional[str] = ...) -> None: ...

class CMsgGCServerVersionUpdated(_message.Message):
    __slots__ = ("server_version",)
    SERVER_VERSION_FIELD_NUMBER: _ClassVar[int]
    server_version: int
    def __init__(self, server_version: _Optional[int] = ...) -> None: ...

class CMsgGCClientVersionUpdated(_message.Message):
    __slots__ = ("client_version",)
    CLIENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    client_version: int
    def __init__(self, client_version: _Optional[int] = ...) -> None: ...

class CMsgGCToGCWebAPIAccountChanged(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CMsgGCToGCRequestPassportItemGrant(_message.Message):
    __slots__ = ("steam_id", "league_id", "reward_flag")
    STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    LEAGUE_ID_FIELD_NUMBER: _ClassVar[int]
    REWARD_FLAG_FIELD_NUMBER: _ClassVar[int]
    steam_id: int
    league_id: int
    reward_flag: int
    def __init__(self, steam_id: _Optional[int] = ..., league_id: _Optional[int] = ..., reward_flag: _Optional[int] = ...) -> None: ...

class CMsgGameServerInfo(_message.Message):
    __slots__ = ("server_public_ip_addr", "server_private_ip_addr", "server_port", "server_tv_port", "server_key", "server_hibernation", "server_type", "server_region", "server_loadavg", "server_tv_broadcast_time", "server_game_time", "server_relay_connected_steam_id", "relay_slots_max", "relays_connected", "relay_clients_connected", "relayed_game_server_steam_id", "parent_relay_count", "tv_secret_code")
    class ServerType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNSPECIFIED: _ClassVar[CMsgGameServerInfo.ServerType]
        GAME: _ClassVar[CMsgGameServerInfo.ServerType]
        PROXY: _ClassVar[CMsgGameServerInfo.ServerType]
    UNSPECIFIED: CMsgGameServerInfo.ServerType
    GAME: CMsgGameServerInfo.ServerType
    PROXY: CMsgGameServerInfo.ServerType
    SERVER_PUBLIC_IP_ADDR_FIELD_NUMBER: _ClassVar[int]
    SERVER_PRIVATE_IP_ADDR_FIELD_NUMBER: _ClassVar[int]
    SERVER_PORT_FIELD_NUMBER: _ClassVar[int]
    SERVER_TV_PORT_FIELD_NUMBER: _ClassVar[int]
    SERVER_KEY_FIELD_NUMBER: _ClassVar[int]
    SERVER_HIBERNATION_FIELD_NUMBER: _ClassVar[int]
    SERVER_TYPE_FIELD_NUMBER: _ClassVar[int]
    SERVER_REGION_FIELD_NUMBER: _ClassVar[int]
    SERVER_LOADAVG_FIELD_NUMBER: _ClassVar[int]
    SERVER_TV_BROADCAST_TIME_FIELD_NUMBER: _ClassVar[int]
    SERVER_GAME_TIME_FIELD_NUMBER: _ClassVar[int]
    SERVER_RELAY_CONNECTED_STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    RELAY_SLOTS_MAX_FIELD_NUMBER: _ClassVar[int]
    RELAYS_CONNECTED_FIELD_NUMBER: _ClassVar[int]
    RELAY_CLIENTS_CONNECTED_FIELD_NUMBER: _ClassVar[int]
    RELAYED_GAME_SERVER_STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    PARENT_RELAY_COUNT_FIELD_NUMBER: _ClassVar[int]
    TV_SECRET_CODE_FIELD_NUMBER: _ClassVar[int]
    server_public_ip_addr: int
    server_private_ip_addr: int
    server_port: int
    server_tv_port: int
    server_key: str
    server_hibernation: bool
    server_type: CMsgGameServerInfo.ServerType
    server_region: int
    server_loadavg: float
    server_tv_broadcast_time: float
    server_game_time: float
    server_relay_connected_steam_id: int
    relay_slots_max: int
    relays_connected: int
    relay_clients_connected: int
    relayed_game_server_steam_id: int
    parent_relay_count: int
    tv_secret_code: int
    def __init__(self, server_public_ip_addr: _Optional[int] = ..., server_private_ip_addr: _Optional[int] = ..., server_port: _Optional[int] = ..., server_tv_port: _Optional[int] = ..., server_key: _Optional[str] = ..., server_hibernation: _Optional[bool] = ..., server_type: _Optional[_Union[CMsgGameServerInfo.ServerType, str]] = ..., server_region: _Optional[int] = ..., server_loadavg: _Optional[float] = ..., server_tv_broadcast_time: _Optional[float] = ..., server_game_time: _Optional[float] = ..., server_relay_connected_steam_id: _Optional[int] = ..., relay_slots_max: _Optional[int] = ..., relays_connected: _Optional[int] = ..., relay_clients_connected: _Optional[int] = ..., relayed_game_server_steam_id: _Optional[int] = ..., parent_relay_count: _Optional[int] = ..., tv_secret_code: _Optional[int] = ...) -> None: ...

class CSOEconEquipSlot(_message.Message):
    __slots__ = ("account_id", "class_id", "slot_id", "item_id", "item_definition")
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    CLASS_ID_FIELD_NUMBER: _ClassVar[int]
    SLOT_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_DEFINITION_FIELD_NUMBER: _ClassVar[int]
    account_id: int
    class_id: int
    slot_id: int
    item_id: int
    item_definition: int
    def __init__(self, account_id: _Optional[int] = ..., class_id: _Optional[int] = ..., slot_id: _Optional[int] = ..., item_id: _Optional[int] = ..., item_definition: _Optional[int] = ...) -> None: ...

class CMsgAdjustEquipSlot(_message.Message):
    __slots__ = ("class_id", "slot_id", "item_id")
    CLASS_ID_FIELD_NUMBER: _ClassVar[int]
    SLOT_ID_FIELD_NUMBER: _ClassVar[int]
    ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    class_id: int
    slot_id: int
    item_id: int
    def __init__(self, class_id: _Optional[int] = ..., slot_id: _Optional[int] = ..., item_id: _Optional[int] = ...) -> None: ...

class CMsgAdjustEquipSlots(_message.Message):
    __slots__ = ("slots", "change_num")
    SLOTS_FIELD_NUMBER: _ClassVar[int]
    CHANGE_NUM_FIELD_NUMBER: _ClassVar[int]
    slots: _containers.RepeatedCompositeFieldContainer[CMsgAdjustEquipSlot]
    change_num: int
    def __init__(self, slots: _Optional[_Iterable[_Union[CMsgAdjustEquipSlot, _Mapping]]] = ..., change_num: _Optional[int] = ...) -> None: ...

class CMsgOpenCrate(_message.Message):
    __slots__ = ("tool_item_id", "subject_item_id", "for_rental", "points_remaining", "volatile_limit")
    TOOL_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    FOR_RENTAL_FIELD_NUMBER: _ClassVar[int]
    POINTS_REMAINING_FIELD_NUMBER: _ClassVar[int]
    VOLATILE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    tool_item_id: int
    subject_item_id: int
    for_rental: bool
    points_remaining: int
    volatile_limit: int
    def __init__(self, tool_item_id: _Optional[int] = ..., subject_item_id: _Optional[int] = ..., for_rental: _Optional[bool] = ..., points_remaining: _Optional[int] = ..., volatile_limit: _Optional[int] = ...) -> None: ...

class CSOEconRentalHistory(_message.Message):
    __slots__ = ("account_id", "crate_item_id", "crate_def_index", "issue_date", "expiration_date")
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    CRATE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    CRATE_DEF_INDEX_FIELD_NUMBER: _ClassVar[int]
    ISSUE_DATE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    account_id: int
    crate_item_id: int
    crate_def_index: int
    issue_date: int
    expiration_date: int
    def __init__(self, account_id: _Optional[int] = ..., crate_item_id: _Optional[int] = ..., crate_def_index: _Optional[int] = ..., issue_date: _Optional[int] = ..., expiration_date: _Optional[int] = ...) -> None: ...

class CMsgAcknowledgeRentalExpiration(_message.Message):
    __slots__ = ("crate_item_id",)
    CRATE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    crate_item_id: int
    def __init__(self, crate_item_id: _Optional[int] = ...) -> None: ...
