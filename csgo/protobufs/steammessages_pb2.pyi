from google.protobuf import descriptor_pb2 as _descriptor_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor
GCProtoBufMsgSrc_FromGC: GCProtoBufMsgSrc
GCProtoBufMsgSrc_FromSteamID: GCProtoBufMsgSrc
GCProtoBufMsgSrc_FromSystem: GCProtoBufMsgSrc
GCProtoBufMsgSrc_ReplySystem: GCProtoBufMsgSrc
GCProtoBufMsgSrc_Unspecified: GCProtoBufMsgSrc
KEY_FIELD_FIELD_NUMBER: _ClassVar[int]
MSGPOOL_HARD_LIMIT_FIELD_NUMBER: _ClassVar[int]
MSGPOOL_SOFT_LIMIT_FIELD_NUMBER: _ClassVar[int]
key_field: _descriptor.FieldDescriptor
msgpool_hard_limit: _descriptor.FieldDescriptor
msgpool_soft_limit: _descriptor.FieldDescriptor

class CChinaAgreementSessions_StartAgreementSessionInGame_Request(_message.Message):
    __slots__ = ["appid", "client_ipaddress", "steamid"]
    APPID_FIELD_NUMBER: _ClassVar[int]
    CLIENT_IPADDRESS_FIELD_NUMBER: _ClassVar[int]
    STEAMID_FIELD_NUMBER: _ClassVar[int]
    appid: int
    client_ipaddress: str
    steamid: int
    def __init__(self, appid: _Optional[int] = ..., steamid: _Optional[int] = ..., client_ipaddress: _Optional[str] = ...) -> None: ...

class CChinaAgreementSessions_StartAgreementSessionInGame_Response(_message.Message):
    __slots__ = ["agreement_url"]
    AGREEMENT_URL_FIELD_NUMBER: _ClassVar[int]
    agreement_url: str
    def __init__(self, agreement_url: _Optional[str] = ...) -> None: ...

class CMsgProtoBufHeader(_message.Message):
    __slots__ = ["client_session_id", "client_steam_id", "eresult", "error_message", "gc_dir_index_source", "gc_msg_src", "ip", "job_id_source", "job_id_target", "source_app_id", "target_job_name"]
    CLIENT_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    CLIENT_STEAM_ID_FIELD_NUMBER: _ClassVar[int]
    ERESULT_FIELD_NUMBER: _ClassVar[int]
    ERROR_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    GC_DIR_INDEX_SOURCE_FIELD_NUMBER: _ClassVar[int]
    GC_MSG_SRC_FIELD_NUMBER: _ClassVar[int]
    IP_FIELD_NUMBER: _ClassVar[int]
    JOB_ID_SOURCE_FIELD_NUMBER: _ClassVar[int]
    JOB_ID_TARGET_FIELD_NUMBER: _ClassVar[int]
    SOURCE_APP_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_JOB_NAME_FIELD_NUMBER: _ClassVar[int]
    client_session_id: int
    client_steam_id: int
    eresult: int
    error_message: str
    gc_dir_index_source: int
    gc_msg_src: GCProtoBufMsgSrc
    ip: int
    job_id_source: int
    job_id_target: int
    source_app_id: int
    target_job_name: str
    def __init__(self, client_steam_id: _Optional[int] = ..., client_session_id: _Optional[int] = ..., source_app_id: _Optional[int] = ..., job_id_source: _Optional[int] = ..., job_id_target: _Optional[int] = ..., target_job_name: _Optional[str] = ..., eresult: _Optional[int] = ..., error_message: _Optional[str] = ..., ip: _Optional[int] = ..., gc_msg_src: _Optional[_Union[GCProtoBufMsgSrc, str]] = ..., gc_dir_index_source: _Optional[int] = ...) -> None: ...

class GCProtoBufMsgSrc(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = []
