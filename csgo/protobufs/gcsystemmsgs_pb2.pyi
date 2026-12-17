from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EGCSystemMsg(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_EGCMsgInvalid: _ClassVar[EGCSystemMsg]
    k_EGCMsgMulti: _ClassVar[EGCSystemMsg]
    k_EGCMsgGenericReply: _ClassVar[EGCSystemMsg]
    k_EGCMsgSystemBase: _ClassVar[EGCSystemMsg]
    k_EGCMsgAchievementAwarded: _ClassVar[EGCSystemMsg]
    k_EGCMsgConCommand: _ClassVar[EGCSystemMsg]
    k_EGCMsgStartPlaying: _ClassVar[EGCSystemMsg]
    k_EGCMsgStopPlaying: _ClassVar[EGCSystemMsg]
    k_EGCMsgStartGameserver: _ClassVar[EGCSystemMsg]
    k_EGCMsgStopGameserver: _ClassVar[EGCSystemMsg]
    k_EGCMsgWGRequest: _ClassVar[EGCSystemMsg]
    k_EGCMsgWGResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetUserGameStatsSchema: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetUserGameStatsSchemaResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetUserStatsDEPRECATED: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetUserStatsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgAppInfoUpdated: _ClassVar[EGCSystemMsg]
    k_EGCMsgValidateSession: _ClassVar[EGCSystemMsg]
    k_EGCMsgValidateSessionResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgLookupAccountFromInput: _ClassVar[EGCSystemMsg]
    k_EGCMsgSendHTTPRequest: _ClassVar[EGCSystemMsg]
    k_EGCMsgSendHTTPRequestResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgPreTestSetup_DEPRECATED: _ClassVar[EGCSystemMsg]
    k_EGCMsgRecordSupportAction: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetAccountDetails_DEPRECATED: _ClassVar[EGCSystemMsg]
    k_EGCMsgReceiveInterAppMessage: _ClassVar[EGCSystemMsg]
    k_EGCMsgFindAccounts: _ClassVar[EGCSystemMsg]
    k_EGCMsgPostAlert: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetLicenses: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetUserStats: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetCommands: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetCommandsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgAddFreeLicense: _ClassVar[EGCSystemMsg]
    k_EGCMsgAddFreeLicenseResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetIPLocation: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetIPLocationResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgSystemStatsSchema: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetSystemStats: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetSystemStatsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgSendEmail: _ClassVar[EGCSystemMsg]
    k_EGCMsgSendEmailResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetEmailTemplate: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetEmailTemplateResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGrantGuestPass: _ClassVar[EGCSystemMsg]
    k_EGCMsgGrantGuestPassResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetAccountDetails: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetAccountDetailsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetPersonaNames: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetPersonaNamesResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgMultiplexMsg: _ClassVar[EGCSystemMsg]
    k_EGCMsgMultiplexMsgResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgWebAPIRegisterInterfaces: _ClassVar[EGCSystemMsg]
    k_EGCMsgWebAPIJobRequest: _ClassVar[EGCSystemMsg]
    k_EGCMsgWebAPIJobRequestHttpResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgWebAPIJobRequestForwardResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgMemCachedGet: _ClassVar[EGCSystemMsg]
    k_EGCMsgMemCachedGetResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgMemCachedSet: _ClassVar[EGCSystemMsg]
    k_EGCMsgMemCachedDelete: _ClassVar[EGCSystemMsg]
    k_EGCMsgMemCachedStats: _ClassVar[EGCSystemMsg]
    k_EGCMsgMemCachedStatsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgMasterSetDirectory: _ClassVar[EGCSystemMsg]
    k_EGCMsgMasterSetDirectoryResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgMasterSetWebAPIRouting: _ClassVar[EGCSystemMsg]
    k_EGCMsgMasterSetWebAPIRoutingResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgMasterSetClientMsgRouting: _ClassVar[EGCSystemMsg]
    k_EGCMsgMasterSetClientMsgRoutingResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgSetOptions: _ClassVar[EGCSystemMsg]
    k_EGCMsgSetOptionsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgSystemBase2: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetPurchaseTrustStatus: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetPurchaseTrustStatusResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgUpdateSession: _ClassVar[EGCSystemMsg]
    k_EGCMsgGCAccountVacStatusChange: _ClassVar[EGCSystemMsg]
    k_EGCMsgCheckFriendship: _ClassVar[EGCSystemMsg]
    k_EGCMsgCheckFriendshipResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetPartnerAccountLink: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetPartnerAccountLinkResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgDPPartnerMicroTxns: _ClassVar[EGCSystemMsg]
    k_EGCMsgDPPartnerMicroTxnsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgVacVerificationChange: _ClassVar[EGCSystemMsg]
    k_EGCMsgAccountPhoneNumberChange: _ClassVar[EGCSystemMsg]
    k_EGCMsgInviteUserToLobby: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetGamePersonalDataCategoriesRequest: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetGamePersonalDataCategoriesResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetGamePersonalDataEntriesRequest: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetGamePersonalDataEntriesResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgTerminateGamePersonalDataEntriesRequest: _ClassVar[EGCSystemMsg]
    k_EGCMsgTerminateGamePersonalDataEntriesResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgRecurringSubscriptionStatusChange: _ClassVar[EGCSystemMsg]
    k_EGCMsgDirectServiceMethod: _ClassVar[EGCSystemMsg]
    k_EGCMsgDirectServiceMethodResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgAppCheersReceived: _ClassVar[EGCSystemMsg]
    k_EGCMsgAppCheersGetAllowedTypes: _ClassVar[EGCSystemMsg]
    k_EGCMsgAppCheersGetAllowedTypesResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgReportMetrics: _ClassVar[EGCSystemMsg]
    k_EGCMsgReportMetricsResponse: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetClanDetails: _ClassVar[EGCSystemMsg]
    k_EGCMsgGetClanDetailsResponse: _ClassVar[EGCSystemMsg]

class ESOMsg(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_ESOMsg_Create: _ClassVar[ESOMsg]
    k_ESOMsg_Update: _ClassVar[ESOMsg]
    k_ESOMsg_Destroy: _ClassVar[ESOMsg]
    k_ESOMsg_CacheSubscribed: _ClassVar[ESOMsg]
    k_ESOMsg_CacheUnsubscribed: _ClassVar[ESOMsg]
    k_ESOMsg_UpdateMultiple: _ClassVar[ESOMsg]
    k_ESOMsg_CacheSubscriptionCheck: _ClassVar[ESOMsg]
    k_ESOMsg_CacheSubscriptionRefresh: _ClassVar[ESOMsg]

class EGCBaseClientMsg(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_EMsgGCClientWelcome: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCServerWelcome: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCClientHello: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCServerHello: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCClientConnectionStatus: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCServerConnectionStatus: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCClientHelloPartner: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCClientHelloPW: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCClientHelloR2: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCClientHelloR3: _ClassVar[EGCBaseClientMsg]
    k_EMsgGCClientHelloR4: _ClassVar[EGCBaseClientMsg]

class EGCToGCMsg(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_EGCToGCMsgMasterAck: _ClassVar[EGCToGCMsg]
    k_EGCToGCMsgMasterAckResponse: _ClassVar[EGCToGCMsg]
    k_EGCToGCMsgRouted: _ClassVar[EGCToGCMsg]
    k_EGCToGCMsgRoutedReply: _ClassVar[EGCToGCMsg]
    k_EMsgUpdateSessionIP: _ClassVar[EGCToGCMsg]
    k_EMsgRequestSessionIP: _ClassVar[EGCToGCMsg]
    k_EMsgRequestSessionIPResponse: _ClassVar[EGCToGCMsg]
    k_EGCToGCMsgMasterStartupComplete: _ClassVar[EGCToGCMsg]

class ECommunityItemClass(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_ECommunityItemClass_Invalid: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_Badge: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_GameCard: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_ProfileBackground: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_Emoticon: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_BoosterPack: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_Consumable: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_GameGoo: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_ProfileModifier: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_Scene: _ClassVar[ECommunityItemClass]
    k_ECommunityItemClass_SalienItem: _ClassVar[ECommunityItemClass]

class ECommunityItemAttribute(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    k_ECommunityItemAttribute_Invalid: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_CardBorder: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_Level: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_IssueNumber: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_TradableTime: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_StorePackageID: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_CommunityItemAppID: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_CommunityItemType: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_ProfileModiferEnabled: _ClassVar[ECommunityItemAttribute]
    k_ECommunityItemAttribute_ExpiryTime: _ClassVar[ECommunityItemAttribute]
k_EGCMsgInvalid: EGCSystemMsg
k_EGCMsgMulti: EGCSystemMsg
k_EGCMsgGenericReply: EGCSystemMsg
k_EGCMsgSystemBase: EGCSystemMsg
k_EGCMsgAchievementAwarded: EGCSystemMsg
k_EGCMsgConCommand: EGCSystemMsg
k_EGCMsgStartPlaying: EGCSystemMsg
k_EGCMsgStopPlaying: EGCSystemMsg
k_EGCMsgStartGameserver: EGCSystemMsg
k_EGCMsgStopGameserver: EGCSystemMsg
k_EGCMsgWGRequest: EGCSystemMsg
k_EGCMsgWGResponse: EGCSystemMsg
k_EGCMsgGetUserGameStatsSchema: EGCSystemMsg
k_EGCMsgGetUserGameStatsSchemaResponse: EGCSystemMsg
k_EGCMsgGetUserStatsDEPRECATED: EGCSystemMsg
k_EGCMsgGetUserStatsResponse: EGCSystemMsg
k_EGCMsgAppInfoUpdated: EGCSystemMsg
k_EGCMsgValidateSession: EGCSystemMsg
k_EGCMsgValidateSessionResponse: EGCSystemMsg
k_EGCMsgLookupAccountFromInput: EGCSystemMsg
k_EGCMsgSendHTTPRequest: EGCSystemMsg
k_EGCMsgSendHTTPRequestResponse: EGCSystemMsg
k_EGCMsgPreTestSetup_DEPRECATED: EGCSystemMsg
k_EGCMsgRecordSupportAction: EGCSystemMsg
k_EGCMsgGetAccountDetails_DEPRECATED: EGCSystemMsg
k_EGCMsgReceiveInterAppMessage: EGCSystemMsg
k_EGCMsgFindAccounts: EGCSystemMsg
k_EGCMsgPostAlert: EGCSystemMsg
k_EGCMsgGetLicenses: EGCSystemMsg
k_EGCMsgGetUserStats: EGCSystemMsg
k_EGCMsgGetCommands: EGCSystemMsg
k_EGCMsgGetCommandsResponse: EGCSystemMsg
k_EGCMsgAddFreeLicense: EGCSystemMsg
k_EGCMsgAddFreeLicenseResponse: EGCSystemMsg
k_EGCMsgGetIPLocation: EGCSystemMsg
k_EGCMsgGetIPLocationResponse: EGCSystemMsg
k_EGCMsgSystemStatsSchema: EGCSystemMsg
k_EGCMsgGetSystemStats: EGCSystemMsg
k_EGCMsgGetSystemStatsResponse: EGCSystemMsg
k_EGCMsgSendEmail: EGCSystemMsg
k_EGCMsgSendEmailResponse: EGCSystemMsg
k_EGCMsgGetEmailTemplate: EGCSystemMsg
k_EGCMsgGetEmailTemplateResponse: EGCSystemMsg
k_EGCMsgGrantGuestPass: EGCSystemMsg
k_EGCMsgGrantGuestPassResponse: EGCSystemMsg
k_EGCMsgGetAccountDetails: EGCSystemMsg
k_EGCMsgGetAccountDetailsResponse: EGCSystemMsg
k_EGCMsgGetPersonaNames: EGCSystemMsg
k_EGCMsgGetPersonaNamesResponse: EGCSystemMsg
k_EGCMsgMultiplexMsg: EGCSystemMsg
k_EGCMsgMultiplexMsgResponse: EGCSystemMsg
k_EGCMsgWebAPIRegisterInterfaces: EGCSystemMsg
k_EGCMsgWebAPIJobRequest: EGCSystemMsg
k_EGCMsgWebAPIJobRequestHttpResponse: EGCSystemMsg
k_EGCMsgWebAPIJobRequestForwardResponse: EGCSystemMsg
k_EGCMsgMemCachedGet: EGCSystemMsg
k_EGCMsgMemCachedGetResponse: EGCSystemMsg
k_EGCMsgMemCachedSet: EGCSystemMsg
k_EGCMsgMemCachedDelete: EGCSystemMsg
k_EGCMsgMemCachedStats: EGCSystemMsg
k_EGCMsgMemCachedStatsResponse: EGCSystemMsg
k_EGCMsgMasterSetDirectory: EGCSystemMsg
k_EGCMsgMasterSetDirectoryResponse: EGCSystemMsg
k_EGCMsgMasterSetWebAPIRouting: EGCSystemMsg
k_EGCMsgMasterSetWebAPIRoutingResponse: EGCSystemMsg
k_EGCMsgMasterSetClientMsgRouting: EGCSystemMsg
k_EGCMsgMasterSetClientMsgRoutingResponse: EGCSystemMsg
k_EGCMsgSetOptions: EGCSystemMsg
k_EGCMsgSetOptionsResponse: EGCSystemMsg
k_EGCMsgSystemBase2: EGCSystemMsg
k_EGCMsgGetPurchaseTrustStatus: EGCSystemMsg
k_EGCMsgGetPurchaseTrustStatusResponse: EGCSystemMsg
k_EGCMsgUpdateSession: EGCSystemMsg
k_EGCMsgGCAccountVacStatusChange: EGCSystemMsg
k_EGCMsgCheckFriendship: EGCSystemMsg
k_EGCMsgCheckFriendshipResponse: EGCSystemMsg
k_EGCMsgGetPartnerAccountLink: EGCSystemMsg
k_EGCMsgGetPartnerAccountLinkResponse: EGCSystemMsg
k_EGCMsgDPPartnerMicroTxns: EGCSystemMsg
k_EGCMsgDPPartnerMicroTxnsResponse: EGCSystemMsg
k_EGCMsgVacVerificationChange: EGCSystemMsg
k_EGCMsgAccountPhoneNumberChange: EGCSystemMsg
k_EGCMsgInviteUserToLobby: EGCSystemMsg
k_EGCMsgGetGamePersonalDataCategoriesRequest: EGCSystemMsg
k_EGCMsgGetGamePersonalDataCategoriesResponse: EGCSystemMsg
k_EGCMsgGetGamePersonalDataEntriesRequest: EGCSystemMsg
k_EGCMsgGetGamePersonalDataEntriesResponse: EGCSystemMsg
k_EGCMsgTerminateGamePersonalDataEntriesRequest: EGCSystemMsg
k_EGCMsgTerminateGamePersonalDataEntriesResponse: EGCSystemMsg
k_EGCMsgRecurringSubscriptionStatusChange: EGCSystemMsg
k_EGCMsgDirectServiceMethod: EGCSystemMsg
k_EGCMsgDirectServiceMethodResponse: EGCSystemMsg
k_EGCMsgAppCheersReceived: EGCSystemMsg
k_EGCMsgAppCheersGetAllowedTypes: EGCSystemMsg
k_EGCMsgAppCheersGetAllowedTypesResponse: EGCSystemMsg
k_EGCMsgReportMetrics: EGCSystemMsg
k_EGCMsgReportMetricsResponse: EGCSystemMsg
k_EGCMsgGetClanDetails: EGCSystemMsg
k_EGCMsgGetClanDetailsResponse: EGCSystemMsg
k_ESOMsg_Create: ESOMsg
k_ESOMsg_Update: ESOMsg
k_ESOMsg_Destroy: ESOMsg
k_ESOMsg_CacheSubscribed: ESOMsg
k_ESOMsg_CacheUnsubscribed: ESOMsg
k_ESOMsg_UpdateMultiple: ESOMsg
k_ESOMsg_CacheSubscriptionCheck: ESOMsg
k_ESOMsg_CacheSubscriptionRefresh: ESOMsg
k_EMsgGCClientWelcome: EGCBaseClientMsg
k_EMsgGCServerWelcome: EGCBaseClientMsg
k_EMsgGCClientHello: EGCBaseClientMsg
k_EMsgGCServerHello: EGCBaseClientMsg
k_EMsgGCClientConnectionStatus: EGCBaseClientMsg
k_EMsgGCServerConnectionStatus: EGCBaseClientMsg
k_EMsgGCClientHelloPartner: EGCBaseClientMsg
k_EMsgGCClientHelloPW: EGCBaseClientMsg
k_EMsgGCClientHelloR2: EGCBaseClientMsg
k_EMsgGCClientHelloR3: EGCBaseClientMsg
k_EMsgGCClientHelloR4: EGCBaseClientMsg
k_EGCToGCMsgMasterAck: EGCToGCMsg
k_EGCToGCMsgMasterAckResponse: EGCToGCMsg
k_EGCToGCMsgRouted: EGCToGCMsg
k_EGCToGCMsgRoutedReply: EGCToGCMsg
k_EMsgUpdateSessionIP: EGCToGCMsg
k_EMsgRequestSessionIP: EGCToGCMsg
k_EMsgRequestSessionIPResponse: EGCToGCMsg
k_EGCToGCMsgMasterStartupComplete: EGCToGCMsg
k_ECommunityItemClass_Invalid: ECommunityItemClass
k_ECommunityItemClass_Badge: ECommunityItemClass
k_ECommunityItemClass_GameCard: ECommunityItemClass
k_ECommunityItemClass_ProfileBackground: ECommunityItemClass
k_ECommunityItemClass_Emoticon: ECommunityItemClass
k_ECommunityItemClass_BoosterPack: ECommunityItemClass
k_ECommunityItemClass_Consumable: ECommunityItemClass
k_ECommunityItemClass_GameGoo: ECommunityItemClass
k_ECommunityItemClass_ProfileModifier: ECommunityItemClass
k_ECommunityItemClass_Scene: ECommunityItemClass
k_ECommunityItemClass_SalienItem: ECommunityItemClass
k_ECommunityItemAttribute_Invalid: ECommunityItemAttribute
k_ECommunityItemAttribute_CardBorder: ECommunityItemAttribute
k_ECommunityItemAttribute_Level: ECommunityItemAttribute
k_ECommunityItemAttribute_IssueNumber: ECommunityItemAttribute
k_ECommunityItemAttribute_TradableTime: ECommunityItemAttribute
k_ECommunityItemAttribute_StorePackageID: ECommunityItemAttribute
k_ECommunityItemAttribute_CommunityItemAppID: ECommunityItemAttribute
k_ECommunityItemAttribute_CommunityItemType: ECommunityItemAttribute
k_ECommunityItemAttribute_ProfileModiferEnabled: ECommunityItemAttribute
k_ECommunityItemAttribute_ExpiryTime: ECommunityItemAttribute

class CMsgGCHVacVerificationChange(_message.Message):
    __slots__ = ("steamid", "appid", "is_verified")
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    APPID_FIELD_NUMBER: _ClassVar[int]
    IS_VERIFIED_FIELD_NUMBER: _ClassVar[int]
    steamid: int
    appid: int
    is_verified: bool
    def __init__(self, steamid: _Optional[int] = ..., appid: _Optional[int] = ..., is_verified: _Optional[bool] = ...) -> None: ...

class CMsgGCHAccountPhoneNumberChange(_message.Message):
    __slots__ = ("steamid", "appid", "phone_id", "is_verified", "is_identifying")
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    APPID_FIELD_NUMBER: _ClassVar[int]
    PHONE_ID_FIELD_NUMBER: _ClassVar[int]
    IS_VERIFIED_FIELD_NUMBER: _ClassVar[int]
    IS_IDENTIFYING_FIELD_NUMBER: _ClassVar[int]
    steamid: int
    appid: int
    phone_id: int
    is_verified: bool
    is_identifying: bool
    def __init__(self, steamid: _Optional[int] = ..., appid: _Optional[int] = ..., phone_id: _Optional[int] = ..., is_verified: _Optional[bool] = ..., is_identifying: _Optional[bool] = ...) -> None: ...

class CMsgGCHInviteUserToLobby(_message.Message):
    __slots__ = ("steamid", "appid", "steamid_invited", "steamid_lobby")
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    APPID_FIELD_NUMBER: _ClassVar[int]
    STEAMID_INVITED_FIELD_NUMBER: _ClassVar[int]
    STEAMID_LOBBY_FIELD_NUMBER: _ClassVar[int]
    steamid: int
    appid: int
    steamid_invited: int
    steamid_lobby: int
    def __init__(self, steamid: _Optional[int] = ..., appid: _Optional[int] = ..., steamid_invited: _Optional[int] = ..., steamid_lobby: _Optional[int] = ...) -> None: ...

class CMsgGCHRecurringSubscriptionStatusChange(_message.Message):
    __slots__ = ("steamid", "appid", "agreementid", "active")
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    APPID_FIELD_NUMBER: _ClassVar[int]
    AGREEMENTID_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    steamid: int
    appid: int
    agreementid: int
    active: bool
    def __init__(self, steamid: _Optional[int] = ..., appid: _Optional[int] = ..., agreementid: _Optional[int] = ..., active: _Optional[bool] = ...) -> None: ...

class CQuest_PublisherAddCommunityItemsToPlayer_Request(_message.Message):
    __slots__ = ("steamid", "appid", "match_item_type", "match_item_class", "prefix_item_name", "attributes", "note")
    class Attribute(_message.Message):
        __slots__ = ("attribute", "value")
        ATTRIBUTE_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        attribute: int
        value: int
        def __init__(self, attribute: _Optional[int] = ..., value: _Optional[int] = ...) -> None: ...
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    APPID_FIELD_NUMBER: _ClassVar[int]
    MATCH_ITEM_TYPE_FIELD_NUMBER: _ClassVar[int]
    MATCH_ITEM_CLASS_FIELD_NUMBER: _ClassVar[int]
    PREFIX_ITEM_NAME_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    steamid: int
    appid: int
    match_item_type: int
    match_item_class: int
    prefix_item_name: str
    attributes: _containers.RepeatedCompositeFieldContainer[CQuest_PublisherAddCommunityItemsToPlayer_Request.Attribute]
    note: str
    def __init__(self, steamid: _Optional[int] = ..., appid: _Optional[int] = ..., match_item_type: _Optional[int] = ..., match_item_class: _Optional[int] = ..., prefix_item_name: _Optional[str] = ..., attributes: _Optional[_Iterable[_Union[CQuest_PublisherAddCommunityItemsToPlayer_Request.Attribute, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class CQuest_PublisherAddCommunityItemsToPlayer_Response(_message.Message):
    __slots__ = ("items_matched", "items_granted")
    ITEMS_MATCHED_FIELD_NUMBER: _ClassVar[int]
    ITEMS_GRANTED_FIELD_NUMBER: _ClassVar[int]
    items_matched: int
    items_granted: int
    def __init__(self, items_matched: _Optional[int] = ..., items_granted: _Optional[int] = ...) -> None: ...

class CCommunity_GamePersonalDataCategoryInfo(_message.Message):
    __slots__ = ("type", "localization_token", "template_file")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    LOCALIZATION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FILE_FIELD_NUMBER: _ClassVar[int]
    type: str
    localization_token: str
    template_file: str
    def __init__(self, type: _Optional[str] = ..., localization_token: _Optional[str] = ..., template_file: _Optional[str] = ...) -> None: ...

class CCommunity_GetGamePersonalDataCategories_Request(_message.Message):
    __slots__ = ("appid",)
    APPID_FIELD_NUMBER: _ClassVar[int]
    appid: int
    def __init__(self, appid: _Optional[int] = ...) -> None: ...

class CCommunity_GetGamePersonalDataCategories_Response(_message.Message):
    __slots__ = ("categories", "app_assets_basename")
    CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    APP_ASSETS_BASENAME_FIELD_NUMBER: _ClassVar[int]
    categories: _containers.RepeatedCompositeFieldContainer[CCommunity_GamePersonalDataCategoryInfo]
    app_assets_basename: str
    def __init__(self, categories: _Optional[_Iterable[_Union[CCommunity_GamePersonalDataCategoryInfo, _Mapping]]] = ..., app_assets_basename: _Optional[str] = ...) -> None: ...

class CCommunity_GetGamePersonalDataEntries_Request(_message.Message):
    __slots__ = ("appid", "steamid", "type", "continue_token")
    APPID_FIELD_NUMBER: _ClassVar[int]
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTINUE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    appid: int
    steamid: int
    type: str
    continue_token: str
    def __init__(self, appid: _Optional[int] = ..., steamid: _Optional[int] = ..., type: _Optional[str] = ..., continue_token: _Optional[str] = ...) -> None: ...

class CCommunity_GetGamePersonalDataEntries_Response(_message.Message):
    __slots__ = ("gceresult", "entries", "continue_token", "continue_text")
    GCERESULT_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    CONTINUE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    CONTINUE_TEXT_FIELD_NUMBER: _ClassVar[int]
    gceresult: int
    entries: _containers.RepeatedScalarFieldContainer[str]
    continue_token: str
    continue_text: str
    def __init__(self, gceresult: _Optional[int] = ..., entries: _Optional[_Iterable[str]] = ..., continue_token: _Optional[str] = ..., continue_text: _Optional[str] = ...) -> None: ...

class CCommunity_TerminateGamePersonalDataEntries_Request(_message.Message):
    __slots__ = ("appid", "steamid")
    APPID_FIELD_NUMBER: _ClassVar[int]
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    appid: int
    steamid: int
    def __init__(self, appid: _Optional[int] = ..., steamid: _Optional[int] = ...) -> None: ...

class CCommunity_TerminateGamePersonalDataEntries_Response(_message.Message):
    __slots__ = ("gceresult",)
    GCERESULT_FIELD_NUMBER: _ClassVar[int]
    gceresult: int
    def __init__(self, gceresult: _Optional[int] = ...) -> None: ...
