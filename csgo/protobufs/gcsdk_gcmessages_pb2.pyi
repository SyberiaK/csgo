import steammessages_pb2 as _steammessages_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class GCClientLauncherType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GCClientLauncherType_DEFAULT: _ClassVar[GCClientLauncherType]
    GCClientLauncherType_PERFECTWORLD: _ClassVar[GCClientLauncherType]
    GCClientLauncherType_STEAMCHINA: _ClassVar[GCClientLauncherType]
    GCClientLauncherType_SOURCE2: _ClassVar[GCClientLauncherType]

class GCConnectionStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GCConnectionStatus_HAVE_SESSION: _ClassVar[GCConnectionStatus]
    GCConnectionStatus_GC_GOING_DOWN: _ClassVar[GCConnectionStatus]
    GCConnectionStatus_NO_SESSION: _ClassVar[GCConnectionStatus]
    GCConnectionStatus_NO_SESSION_IN_LOGON_QUEUE: _ClassVar[GCConnectionStatus]
    GCConnectionStatus_NO_STEAM: _ClassVar[GCConnectionStatus]
GCClientLauncherType_DEFAULT: GCClientLauncherType
GCClientLauncherType_PERFECTWORLD: GCClientLauncherType
GCClientLauncherType_STEAMCHINA: GCClientLauncherType
GCClientLauncherType_SOURCE2: GCClientLauncherType
GCConnectionStatus_HAVE_SESSION: GCConnectionStatus
GCConnectionStatus_GC_GOING_DOWN: GCConnectionStatus
GCConnectionStatus_NO_SESSION: GCConnectionStatus
GCConnectionStatus_NO_SESSION_IN_LOGON_QUEUE: GCConnectionStatus
GCConnectionStatus_NO_STEAM: GCConnectionStatus

class CMsgSOIDOwner(_message.Message):
    __slots__ = ("type", "id")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    type: int
    id: int
    def __init__(self, type: _Optional[int] = ..., id: _Optional[int] = ...) -> None: ...

class CMsgSOSingleObject(_message.Message):
    __slots__ = ("type_id", "object_data", "version", "owner_soid")
    TYPE_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_DATA_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    OWNER_SOID_FIELD_NUMBER: _ClassVar[int]
    type_id: int
    object_data: bytes
    version: int
    owner_soid: CMsgSOIDOwner
    def __init__(self, type_id: _Optional[int] = ..., object_data: _Optional[bytes] = ..., version: _Optional[int] = ..., owner_soid: _Optional[_Union[CMsgSOIDOwner, _Mapping]] = ...) -> None: ...

class CMsgSOMultipleObjects(_message.Message):
    __slots__ = ("objects_modified", "version", "owner_soid")
    class SingleObject(_message.Message):
        __slots__ = ("type_id", "object_data")
        TYPE_ID_FIELD_NUMBER: _ClassVar[int]
        OBJECT_DATA_FIELD_NUMBER: _ClassVar[int]
        type_id: int
        object_data: bytes
        def __init__(self, type_id: _Optional[int] = ..., object_data: _Optional[bytes] = ...) -> None: ...
    OBJECTS_MODIFIED_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    OWNER_SOID_FIELD_NUMBER: _ClassVar[int]
    objects_modified: _containers.RepeatedCompositeFieldContainer[CMsgSOMultipleObjects.SingleObject]
    version: int
    owner_soid: CMsgSOIDOwner
    def __init__(self, objects_modified: _Optional[_Iterable[_Union[CMsgSOMultipleObjects.SingleObject, _Mapping]]] = ..., version: _Optional[int] = ..., owner_soid: _Optional[_Union[CMsgSOIDOwner, _Mapping]] = ...) -> None: ...

class CMsgSOCacheSubscribed(_message.Message):
    __slots__ = ("objects", "version", "owner_soid")
    class SubscribedType(_message.Message):
        __slots__ = ("type_id", "object_data")
        TYPE_ID_FIELD_NUMBER: _ClassVar[int]
        OBJECT_DATA_FIELD_NUMBER: _ClassVar[int]
        type_id: int
        object_data: _containers.RepeatedScalarFieldContainer[bytes]
        def __init__(self, type_id: _Optional[int] = ..., object_data: _Optional[_Iterable[bytes]] = ...) -> None: ...
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    OWNER_SOID_FIELD_NUMBER: _ClassVar[int]
    objects: _containers.RepeatedCompositeFieldContainer[CMsgSOCacheSubscribed.SubscribedType]
    version: int
    owner_soid: CMsgSOIDOwner
    def __init__(self, objects: _Optional[_Iterable[_Union[CMsgSOCacheSubscribed.SubscribedType, _Mapping]]] = ..., version: _Optional[int] = ..., owner_soid: _Optional[_Union[CMsgSOIDOwner, _Mapping]] = ...) -> None: ...

class CMsgSOCacheUnsubscribed(_message.Message):
    __slots__ = ("owner_soid",)
    OWNER_SOID_FIELD_NUMBER: _ClassVar[int]
    owner_soid: CMsgSOIDOwner
    def __init__(self, owner_soid: _Optional[_Union[CMsgSOIDOwner, _Mapping]] = ...) -> None: ...

class CMsgSOCacheSubscriptionCheck(_message.Message):
    __slots__ = ("version", "owner_soid")
    VERSION_FIELD_NUMBER: _ClassVar[int]
    OWNER_SOID_FIELD_NUMBER: _ClassVar[int]
    version: int
    owner_soid: CMsgSOIDOwner
    def __init__(self, version: _Optional[int] = ..., owner_soid: _Optional[_Union[CMsgSOIDOwner, _Mapping]] = ...) -> None: ...

class CMsgSOCacheSubscriptionRefresh(_message.Message):
    __slots__ = ("owner_soid",)
    OWNER_SOID_FIELD_NUMBER: _ClassVar[int]
    owner_soid: CMsgSOIDOwner
    def __init__(self, owner_soid: _Optional[_Union[CMsgSOIDOwner, _Mapping]] = ...) -> None: ...

class CMsgSOCacheVersion(_message.Message):
    __slots__ = ("version",)
    VERSION_FIELD_NUMBER: _ClassVar[int]
    version: int
    def __init__(self, version: _Optional[int] = ...) -> None: ...

class CMsgAccountDetails(_message.Message):
    __slots__ = ("valid", "account_name", "public_profile", "public_inventory", "vac_banned", "cyber_cafe", "school_account", "free_trial_account", "subscribed", "low_violence", "limited", "trusted", "package", "time_cached", "account_locked", "community_banned", "trade_banned", "eligible_for_community_market")
    VALID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_NAME_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_PROFILE_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_INVENTORY_FIELD_NUMBER: _ClassVar[int]
    VAC_BANNED_FIELD_NUMBER: _ClassVar[int]
    CYBER_CAFE_FIELD_NUMBER: _ClassVar[int]
    SCHOOL_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    FREE_TRIAL_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBED_FIELD_NUMBER: _ClassVar[int]
    LOW_VIOLENCE_FIELD_NUMBER: _ClassVar[int]
    LIMITED_FIELD_NUMBER: _ClassVar[int]
    TRUSTED_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_FIELD_NUMBER: _ClassVar[int]
    TIME_CACHED_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_LOCKED_FIELD_NUMBER: _ClassVar[int]
    COMMUNITY_BANNED_FIELD_NUMBER: _ClassVar[int]
    TRADE_BANNED_FIELD_NUMBER: _ClassVar[int]
    ELIGIBLE_FOR_COMMUNITY_MARKET_FIELD_NUMBER: _ClassVar[int]
    valid: bool
    account_name: str
    public_profile: bool
    public_inventory: bool
    vac_banned: bool
    cyber_cafe: bool
    school_account: bool
    free_trial_account: bool
    subscribed: bool
    low_violence: bool
    limited: bool
    trusted: bool
    package: int
    time_cached: int
    account_locked: bool
    community_banned: bool
    trade_banned: bool
    eligible_for_community_market: bool
    def __init__(self, valid: _Optional[bool] = ..., account_name: _Optional[str] = ..., public_profile: _Optional[bool] = ..., public_inventory: _Optional[bool] = ..., vac_banned: _Optional[bool] = ..., cyber_cafe: _Optional[bool] = ..., school_account: _Optional[bool] = ..., free_trial_account: _Optional[bool] = ..., subscribed: _Optional[bool] = ..., low_violence: _Optional[bool] = ..., limited: _Optional[bool] = ..., trusted: _Optional[bool] = ..., package: _Optional[int] = ..., time_cached: _Optional[int] = ..., account_locked: _Optional[bool] = ..., community_banned: _Optional[bool] = ..., trade_banned: _Optional[bool] = ..., eligible_for_community_market: _Optional[bool] = ...) -> None: ...

class CMsgGCMultiplexMessage(_message.Message):
    __slots__ = ("msgtype", "payload", "steamids", "replytogc")
    MSGTYPE_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    STEAMIDS_FIELD_NUMBER: _ClassVar[int]
    REPLYTOGC_FIELD_NUMBER: _ClassVar[int]
    msgtype: int
    payload: bytes
    steamids: _containers.RepeatedScalarFieldContainer[int]
    replytogc: bool
    def __init__(self, msgtype: _Optional[int] = ..., payload: _Optional[bytes] = ..., steamids: _Optional[_Iterable[int]] = ..., replytogc: _Optional[bool] = ...) -> None: ...

class CMsgGCMultiplexMessage_Response(_message.Message):
    __slots__ = ("msgtype",)
    MSGTYPE_FIELD_NUMBER: _ClassVar[int]
    msgtype: int
    def __init__(self, msgtype: _Optional[int] = ...) -> None: ...

class CGCToGCMsgMasterAck(_message.Message):
    __slots__ = ("dir_index", "gc_type")
    DIR_INDEX_FIELD_NUMBER: _ClassVar[int]
    GC_TYPE_FIELD_NUMBER: _ClassVar[int]
    dir_index: int
    gc_type: int
    def __init__(self, dir_index: _Optional[int] = ..., gc_type: _Optional[int] = ...) -> None: ...

class CGCToGCMsgMasterAck_Response(_message.Message):
    __slots__ = ("eresult",)
    ERESULT_FIELD_NUMBER: _ClassVar[int]
    eresult: int
    def __init__(self, eresult: _Optional[int] = ...) -> None: ...

class CGCToGCMsgMasterStartupComplete(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CGCToGCMsgRouted(_message.Message):
    __slots__ = ("msg_type", "sender_id", "net_message", "ip")
    MSG_TYPE_FIELD_NUMBER: _ClassVar[int]
    SENDER_ID_FIELD_NUMBER: _ClassVar[int]
    NET_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    msg_type: int
    sender_id: int
    net_message: bytes
    ip: int
    def __init__(self, msg_type: _Optional[int] = ..., sender_id: _Optional[int] = ..., net_message: _Optional[bytes] = ..., ip: _Optional[int] = ...) -> None: ...

class CGCToGCMsgRoutedReply(_message.Message):
    __slots__ = ("msg_type", "net_message")
    MSG_TYPE_FIELD_NUMBER: _ClassVar[int]
    NET_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    msg_type: int
    net_message: bytes
    def __init__(self, msg_type: _Optional[int] = ..., net_message: _Optional[bytes] = ...) -> None: ...

class CMsgGCUpdateSessionIP(_message.Message):
    __slots__ = ("steamid", "ip")
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    steamid: int
    ip: int
    def __init__(self, steamid: _Optional[int] = ..., ip: _Optional[int] = ...) -> None: ...

class CMsgGCRequestSessionIP(_message.Message):
    __slots__ = ("steamid",)
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    steamid: int
    def __init__(self, steamid: _Optional[int] = ...) -> None: ...

class CMsgGCRequestSessionIPResponse(_message.Message):
    __slots__ = ("ip",)
    IP_FIELD_NUMBER: _ClassVar[int]
    ip: int
    def __init__(self, ip: _Optional[int] = ...) -> None: ...

class CMsgSOCacheHaveVersion(_message.Message):
    __slots__ = ("soid", "version")
    SOID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    soid: CMsgSOIDOwner
    version: int
    def __init__(self, soid: _Optional[_Union[CMsgSOIDOwner, _Mapping]] = ..., version: _Optional[int] = ...) -> None: ...

class CMsgClientHello(_message.Message):
    __slots__ = ("version", "socache_have_versions", "client_session_need", "client_launcher", "partner_srcid", "partner_accountid", "partner_accountflags", "partner_accountbalance", "steam_launcher")
    VERSION_FIELD_NUMBER: _ClassVar[int]
    SOCACHE_HAVE_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    CLIENT_SESSION_NEED_FIELD_NUMBER: _ClassVar[int]
    CLIENT_LAUNCHER_FIELD_NUMBER: _ClassVar[int]
    PARTNER_SRCID_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ACCOUNTID_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ACCOUNTFLAGS_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ACCOUNTBALANCE_FIELD_NUMBER: _ClassVar[int]
    STEAM_LAUNCHER_FIELD_NUMBER: _ClassVar[int]
    version: int
    socache_have_versions: _containers.RepeatedCompositeFieldContainer[CMsgSOCacheHaveVersion]
    client_session_need: int
    client_launcher: int
    partner_srcid: int
    partner_accountid: int
    partner_accountflags: int
    partner_accountbalance: int
    steam_launcher: int
    def __init__(self, version: _Optional[int] = ..., socache_have_versions: _Optional[_Iterable[_Union[CMsgSOCacheHaveVersion, _Mapping]]] = ..., client_session_need: _Optional[int] = ..., client_launcher: _Optional[int] = ..., partner_srcid: _Optional[int] = ..., partner_accountid: _Optional[int] = ..., partner_accountflags: _Optional[int] = ..., partner_accountbalance: _Optional[int] = ..., steam_launcher: _Optional[int] = ...) -> None: ...

class CMsgServerHello(_message.Message):
    __slots__ = ("version", "socache_have_versions", "legacy_client_session_need", "client_launcher", "legacy_steamdatagram_routing", "required_internal_addr", "steamdatagram_login", "socache_control")
    VERSION_FIELD_NUMBER: _ClassVar[int]
    SOCACHE_HAVE_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    LEGACY_CLIENT_SESSION_NEED_FIELD_NUMBER: _ClassVar[int]
    CLIENT_LAUNCHER_FIELD_NUMBER: _ClassVar[int]
    LEGACY_STEAMDATAGRAM_ROUTING_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_INTERNAL_ADDR_FIELD_NUMBER: _ClassVar[int]
    STEAMDATAGRAM_LOGIN_FIELD_NUMBER: _ClassVar[int]
    SOCACHE_CONTROL_FIELD_NUMBER: _ClassVar[int]
    version: int
    socache_have_versions: _containers.RepeatedCompositeFieldContainer[CMsgSOCacheHaveVersion]
    legacy_client_session_need: int
    client_launcher: int
    legacy_steamdatagram_routing: bytes
    required_internal_addr: int
    steamdatagram_login: bytes
    socache_control: int
    def __init__(self, version: _Optional[int] = ..., socache_have_versions: _Optional[_Iterable[_Union[CMsgSOCacheHaveVersion, _Mapping]]] = ..., legacy_client_session_need: _Optional[int] = ..., client_launcher: _Optional[int] = ..., legacy_steamdatagram_routing: _Optional[bytes] = ..., required_internal_addr: _Optional[int] = ..., steamdatagram_login: _Optional[bytes] = ..., socache_control: _Optional[int] = ...) -> None: ...

class CMsgClientWelcome(_message.Message):
    __slots__ = ("version", "game_data", "outofdate_subscribed_caches", "uptodate_subscribed_caches", "location", "game_data2", "rtime32_gc_welcome_timestamp", "currency", "balance", "balance_url", "txn_country_code")
    class Location(_message.Message):
        __slots__ = ("latitude", "longitude", "country")
        LATITUDE_FIELD_NUMBER: _ClassVar[int]
        LONGITUDE_FIELD_NUMBER: _ClassVar[int]
        COUNTRY_FIELD_NUMBER: _ClassVar[int]
        latitude: float
        longitude: float
        country: str
        def __init__(self, latitude: _Optional[float] = ..., longitude: _Optional[float] = ..., country: _Optional[str] = ...) -> None: ...
    VERSION_FIELD_NUMBER: _ClassVar[int]
    GAME_DATA_FIELD_NUMBER: _ClassVar[int]
    OUTOFDATE_SUBSCRIBED_CACHES_FIELD_NUMBER: _ClassVar[int]
    UPTODATE_SUBSCRIBED_CACHES_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    GAME_DATA2_FIELD_NUMBER: _ClassVar[int]
    RTIME32_GC_WELCOME_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    BALANCE_FIELD_NUMBER: _ClassVar[int]
    BALANCE_URL_FIELD_NUMBER: _ClassVar[int]
    TXN_COUNTRY_CODE_FIELD_NUMBER: _ClassVar[int]
    version: int
    game_data: bytes
    outofdate_subscribed_caches: _containers.RepeatedCompositeFieldContainer[CMsgSOCacheSubscribed]
    uptodate_subscribed_caches: _containers.RepeatedCompositeFieldContainer[CMsgSOCacheSubscriptionCheck]
    location: CMsgClientWelcome.Location
    game_data2: bytes
    rtime32_gc_welcome_timestamp: int
    currency: int
    balance: int
    balance_url: str
    txn_country_code: str
    def __init__(self, version: _Optional[int] = ..., game_data: _Optional[bytes] = ..., outofdate_subscribed_caches: _Optional[_Iterable[_Union[CMsgSOCacheSubscribed, _Mapping]]] = ..., uptodate_subscribed_caches: _Optional[_Iterable[_Union[CMsgSOCacheSubscriptionCheck, _Mapping]]] = ..., location: _Optional[_Union[CMsgClientWelcome.Location, _Mapping]] = ..., game_data2: _Optional[bytes] = ..., rtime32_gc_welcome_timestamp: _Optional[int] = ..., currency: _Optional[int] = ..., balance: _Optional[int] = ..., balance_url: _Optional[str] = ..., txn_country_code: _Optional[str] = ...) -> None: ...

class CMsgConnectionStatus(_message.Message):
    __slots__ = ("status", "client_session_need", "queue_position", "queue_size", "wait_seconds", "estimated_wait_seconds_remaining")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CLIENT_SESSION_NEED_FIELD_NUMBER: _ClassVar[int]
    QUEUE_POSITION_FIELD_NUMBER: _ClassVar[int]
    QUEUE_SIZE_FIELD_NUMBER: _ClassVar[int]
    WAIT_SECONDS_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_WAIT_SECONDS_REMAINING_FIELD_NUMBER: _ClassVar[int]
    status: GCConnectionStatus
    client_session_need: int
    queue_position: int
    queue_size: int
    wait_seconds: int
    estimated_wait_seconds_remaining: int
    def __init__(self, status: _Optional[_Union[GCConnectionStatus, str]] = ..., client_session_need: _Optional[int] = ..., queue_position: _Optional[int] = ..., queue_size: _Optional[int] = ..., wait_seconds: _Optional[int] = ..., estimated_wait_seconds_remaining: _Optional[int] = ...) -> None: ...

class CWorkshop_PopulateItemDescriptions_Request(_message.Message):
    __slots__ = ("appid", "languages")
    class SingleItemDescription(_message.Message):
        __slots__ = ("gameitemid", "item_description", "one_per_account")
        GAMEITEMID_FIELD_NUMBER: _ClassVar[int]
        ITEM_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
        ONE_PER_ACCOUNT_FIELD_NUMBER: _ClassVar[int]
        gameitemid: int
        item_description: str
        one_per_account: bool
        def __init__(self, gameitemid: _Optional[int] = ..., item_description: _Optional[str] = ..., one_per_account: _Optional[bool] = ...) -> None: ...
    class ItemDescriptionsLanguageBlock(_message.Message):
        __slots__ = ("language", "descriptions")
        LANGUAGE_FIELD_NUMBER: _ClassVar[int]
        DESCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
        language: str
        descriptions: _containers.RepeatedCompositeFieldContainer[CWorkshop_PopulateItemDescriptions_Request.SingleItemDescription]
        def __init__(self, language: _Optional[str] = ..., descriptions: _Optional[_Iterable[_Union[CWorkshop_PopulateItemDescriptions_Request.SingleItemDescription, _Mapping]]] = ...) -> None: ...
    APPID_FIELD_NUMBER: _ClassVar[int]
    LANGUAGES_FIELD_NUMBER: _ClassVar[int]
    appid: int
    languages: _containers.RepeatedCompositeFieldContainer[CWorkshop_PopulateItemDescriptions_Request.ItemDescriptionsLanguageBlock]
    def __init__(self, appid: _Optional[int] = ..., languages: _Optional[_Iterable[_Union[CWorkshop_PopulateItemDescriptions_Request.ItemDescriptionsLanguageBlock, _Mapping]]] = ...) -> None: ...

class CWorkshop_GetContributors_Request(_message.Message):
    __slots__ = ("appid", "gameitemid")
    APPID_FIELD_NUMBER: _ClassVar[int]
    GAMEITEMID_FIELD_NUMBER: _ClassVar[int]
    appid: int
    gameitemid: int
    def __init__(self, appid: _Optional[int] = ..., gameitemid: _Optional[int] = ...) -> None: ...

class CWorkshop_GetContributors_Response(_message.Message):
    __slots__ = ("contributors",)
    CONTRIBUTORS_FIELD_NUMBER: _ClassVar[int]
    contributors: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, contributors: _Optional[_Iterable[int]] = ...) -> None: ...

class CWorkshop_SetItemPaymentRules_Request(_message.Message):
    __slots__ = ("appid", "gameitemid", "associated_workshop_files", "partner_accounts", "validate_only", "make_workshop_files_subscribable", "associated_workshop_file_for_direct_payments")
    class WorkshopItemPaymentRule(_message.Message):
        __slots__ = ("workshop_file_id", "revenue_percentage", "rule_description", "rule_type")
        WORKSHOP_FILE_ID_FIELD_NUMBER: _ClassVar[int]
        REVENUE_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
        RULE_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
        RULE_TYPE_FIELD_NUMBER: _ClassVar[int]
        workshop_file_id: int
        revenue_percentage: float
        rule_description: str
        rule_type: int
        def __init__(self, workshop_file_id: _Optional[int] = ..., revenue_percentage: _Optional[float] = ..., rule_description: _Optional[str] = ..., rule_type: _Optional[int] = ...) -> None: ...
    class WorkshopDirectPaymentRule(_message.Message):
        __slots__ = ("workshop_file_id", "rule_description")
        WORKSHOP_FILE_ID_FIELD_NUMBER: _ClassVar[int]
        RULE_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
        workshop_file_id: int
        rule_description: str
        def __init__(self, workshop_file_id: _Optional[int] = ..., rule_description: _Optional[str] = ...) -> None: ...
    class PartnerItemPaymentRule(_message.Message):
        __slots__ = ("account_id", "revenue_percentage", "rule_description")
        ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
        REVENUE_PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
        RULE_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
        account_id: int
        revenue_percentage: float
        rule_description: str
        def __init__(self, account_id: _Optional[int] = ..., revenue_percentage: _Optional[float] = ..., rule_description: _Optional[str] = ...) -> None: ...
    APPID_FIELD_NUMBER: _ClassVar[int]
    GAMEITEMID_FIELD_NUMBER: _ClassVar[int]
    ASSOCIATED_WORKSHOP_FILES_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    VALIDATE_ONLY_FIELD_NUMBER: _ClassVar[int]
    MAKE_WORKSHOP_FILES_SUBSCRIBABLE_FIELD_NUMBER: _ClassVar[int]
    ASSOCIATED_WORKSHOP_FILE_FOR_DIRECT_PAYMENTS_FIELD_NUMBER: _ClassVar[int]
    appid: int
    gameitemid: int
    associated_workshop_files: _containers.RepeatedCompositeFieldContainer[CWorkshop_SetItemPaymentRules_Request.WorkshopItemPaymentRule]
    partner_accounts: _containers.RepeatedCompositeFieldContainer[CWorkshop_SetItemPaymentRules_Request.PartnerItemPaymentRule]
    validate_only: bool
    make_workshop_files_subscribable: bool
    associated_workshop_file_for_direct_payments: CWorkshop_SetItemPaymentRules_Request.WorkshopDirectPaymentRule
    def __init__(self, appid: _Optional[int] = ..., gameitemid: _Optional[int] = ..., associated_workshop_files: _Optional[_Iterable[_Union[CWorkshop_SetItemPaymentRules_Request.WorkshopItemPaymentRule, _Mapping]]] = ..., partner_accounts: _Optional[_Iterable[_Union[CWorkshop_SetItemPaymentRules_Request.PartnerItemPaymentRule, _Mapping]]] = ..., validate_only: _Optional[bool] = ..., make_workshop_files_subscribable: _Optional[bool] = ..., associated_workshop_file_for_direct_payments: _Optional[_Union[CWorkshop_SetItemPaymentRules_Request.WorkshopDirectPaymentRule, _Mapping]] = ...) -> None: ...

class CWorkshop_SetItemPaymentRules_Response(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CGameServers_AggregationQuery_Request(_message.Message):
    __slots__ = ("filter", "group_fields")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELDS_FIELD_NUMBER: _ClassVar[int]
    filter: str
    group_fields: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, filter: _Optional[str] = ..., group_fields: _Optional[_Iterable[str]] = ...) -> None: ...

class CGameServers_AggregationQuery_Response(_message.Message):
    __slots__ = ("groups",)
    class Group(_message.Message):
        __slots__ = ("group_values", "servers_empty", "servers_full", "servers_total", "players_humans", "players_bots", "player_capacity")
        GROUP_VALUES_FIELD_NUMBER: _ClassVar[int]
        SERVERS_EMPTY_FIELD_NUMBER: _ClassVar[int]
        SERVERS_FULL_FIELD_NUMBER: _ClassVar[int]
        SERVERS_TOTAL_FIELD_NUMBER: _ClassVar[int]
        PLAYERS_HUMANS_FIELD_NUMBER: _ClassVar[int]
        PLAYERS_BOTS_FIELD_NUMBER: _ClassVar[int]
        PLAYER_CAPACITY_FIELD_NUMBER: _ClassVar[int]
        group_values: _containers.RepeatedScalarFieldContainer[str]
        servers_empty: int
        servers_full: int
        servers_total: int
        players_humans: int
        players_bots: int
        player_capacity: int
        def __init__(self, group_values: _Optional[_Iterable[str]] = ..., servers_empty: _Optional[int] = ..., servers_full: _Optional[int] = ..., servers_total: _Optional[int] = ..., players_humans: _Optional[int] = ..., players_bots: _Optional[int] = ..., player_capacity: _Optional[int] = ...) -> None: ...
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[CGameServers_AggregationQuery_Response.Group]
    def __init__(self, groups: _Optional[_Iterable[_Union[CGameServers_AggregationQuery_Response.Group, _Mapping]]] = ...) -> None: ...

class CWorkshop_AddSpecialPayment_Request(_message.Message):
    __slots__ = ("appid", "gameitemid", "date", "payment_us_usd", "payment_row_usd")
    APPID_FIELD_NUMBER: _ClassVar[int]
    GAMEITEMID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_US_USD_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_ROW_USD_FIELD_NUMBER: _ClassVar[int]
    appid: int
    gameitemid: int
    date: str
    payment_us_usd: int
    payment_row_usd: int
    def __init__(self, appid: _Optional[int] = ..., gameitemid: _Optional[int] = ..., date: _Optional[str] = ..., payment_us_usd: _Optional[int] = ..., payment_row_usd: _Optional[int] = ...) -> None: ...

class CWorkshop_AddSpecialPayment_Response(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CProductInfo_SetRichPresenceLocalization_Request(_message.Message):
    __slots__ = ("appid", "languages", "steamid")
    class Token(_message.Message):
        __slots__ = ("token", "value")
        TOKEN_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        token: str
        value: str
        def __init__(self, token: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    class LanguageSection(_message.Message):
        __slots__ = ("language", "tokens")
        LANGUAGE_FIELD_NUMBER: _ClassVar[int]
        TOKENS_FIELD_NUMBER: _ClassVar[int]
        language: str
        tokens: _containers.RepeatedCompositeFieldContainer[CProductInfo_SetRichPresenceLocalization_Request.Token]
        def __init__(self, language: _Optional[str] = ..., tokens: _Optional[_Iterable[_Union[CProductInfo_SetRichPresenceLocalization_Request.Token, _Mapping]]] = ...) -> None: ...
    APPID_FIELD_NUMBER: _ClassVar[int]
    LANGUAGES_FIELD_NUMBER: _ClassVar[int]
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    appid: int
    languages: _containers.RepeatedCompositeFieldContainer[CProductInfo_SetRichPresenceLocalization_Request.LanguageSection]
    steamid: int
    def __init__(self, appid: _Optional[int] = ..., languages: _Optional[_Iterable[_Union[CProductInfo_SetRichPresenceLocalization_Request.LanguageSection, _Mapping]]] = ..., steamid: _Optional[int] = ...) -> None: ...

class CProductInfo_SetRichPresenceLocalization_Response(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CMsgSerializedSOCache(_message.Message):
    __slots__ = ("file_version", "caches", "gc_socache_file_version")
    class TypeCache(_message.Message):
        __slots__ = ("type", "objects", "service_id")
        TYPE_FIELD_NUMBER: _ClassVar[int]
        OBJECTS_FIELD_NUMBER: _ClassVar[int]
        SERVICE_ID_FIELD_NUMBER: _ClassVar[int]
        type: int
        objects: _containers.RepeatedScalarFieldContainer[bytes]
        service_id: int
        def __init__(self, type: _Optional[int] = ..., objects: _Optional[_Iterable[bytes]] = ..., service_id: _Optional[int] = ...) -> None: ...
    class Cache(_message.Message):
        __slots__ = ("type", "id", "versions", "type_caches")
        class Version(_message.Message):
            __slots__ = ("service", "version")
            SERVICE_FIELD_NUMBER: _ClassVar[int]
            VERSION_FIELD_NUMBER: _ClassVar[int]
            service: int
            version: int
            def __init__(self, service: _Optional[int] = ..., version: _Optional[int] = ...) -> None: ...
        TYPE_FIELD_NUMBER: _ClassVar[int]
        ID_FIELD_NUMBER: _ClassVar[int]
        VERSIONS_FIELD_NUMBER: _ClassVar[int]
        TYPE_CACHES_FIELD_NUMBER: _ClassVar[int]
        type: int
        id: int
        versions: _containers.RepeatedCompositeFieldContainer[CMsgSerializedSOCache.Cache.Version]
        type_caches: _containers.RepeatedCompositeFieldContainer[CMsgSerializedSOCache.TypeCache]
        def __init__(self, type: _Optional[int] = ..., id: _Optional[int] = ..., versions: _Optional[_Iterable[_Union[CMsgSerializedSOCache.Cache.Version, _Mapping]]] = ..., type_caches: _Optional[_Iterable[_Union[CMsgSerializedSOCache.TypeCache, _Mapping]]] = ...) -> None: ...
    FILE_VERSION_FIELD_NUMBER: _ClassVar[int]
    CACHES_FIELD_NUMBER: _ClassVar[int]
    GC_SOCACHE_FILE_VERSION_FIELD_NUMBER: _ClassVar[int]
    file_version: int
    caches: _containers.RepeatedCompositeFieldContainer[CMsgSerializedSOCache.Cache]
    gc_socache_file_version: int
    def __init__(self, file_version: _Optional[int] = ..., caches: _Optional[_Iterable[_Union[CMsgSerializedSOCache.Cache, _Mapping]]] = ..., gc_socache_file_version: _Optional[int] = ...) -> None: ...
