"""Named constants for the ModemManager D-Bus API values used by ofono2mm.

These are plain int class attributes rather than enum.IntEnum/IntFlag because
dbus_fast's Variant() rejects int subclasses, so they can be passed straight
into Variant(), signals and property getters.
Flag-style groups can be combined with ``|``.
"""


class ModemState:
    """MMModemState: overall modem state."""

    FAILED = -1
    UNKNOWN = 0
    INITIALIZING = 1
    LOCKED = 2
    DISABLED = 3
    DISABLING = 4
    ENABLING = 5
    ENABLED = 6
    SEARCHING = 7
    REGISTERED = 8
    DISCONNECTING = 9
    CONNECTING = 10
    CONNECTED = 11


class ModemStateFailedReason:
    """MMModemStateFailedReason: why the modem is in the FAILED state."""

    NONE = 0
    UNKNOWN = 1
    SIM_MISSING = 2
    SIM_ERROR = 3
    UNKNOWN_CAPABILITIES = 4
    ESIM_WITHOUT_PROFILES = 5


class ModemStateChangeReason:
    """MMModemStateChangeReason: reason passed with the StateChanged signal."""

    UNKNOWN = 0
    USER_REQUESTED = 1
    SUSPEND = 2
    FAILURE = 3


class ModemPowerState:
    """MMModemPowerState: radio power state."""

    UNKNOWN = 0
    OFF = 1
    LOW = 2
    ON = 3


class ModemLock:
    """MMModemLock: the lock currently preventing the modem from being used."""

    UNKNOWN = 0
    NONE = 1
    SIM_PIN = 2
    SIM_PIN2 = 3
    SIM_PUK = 4
    SIM_PUK2 = 5
    PH_SP_PIN = 6
    PH_SP_PUK = 7
    PH_NET_PIN = 8
    PH_NET_PUK = 9
    PH_SIM_PIN = 10
    PH_CORP_PIN = 11
    PH_CORP_PUK = 12
    PH_FSIM_PIN = 13
    PH_FSIM_PUK = 14
    PH_NETSUB_PIN = 15
    PH_NETSUB_PUK = 16


class ModemCapability:
    """MMModemCapability: radio technology families the modem supports."""

    NONE = 0
    POTS = 1 << 0
    CDMA_EVDO = 1 << 1
    GSM_UMTS = 1 << 2
    LTE = 1 << 3
    IRIDIUM = 1 << 5
    NR5G = 1 << 6
    TDS = 1 << 7


class ModemMode:
    """MMModemMode: allowed/preferred radio generations."""

    NONE = 0
    CS = 1 << 0
    MODE_2G = 1 << 1
    MODE_3G = 1 << 2
    MODE_4G = 1 << 3
    MODE_5G = 1 << 4


class ModemAccessTechnology:
    """MMModemAccessTechnology: access technology currently in use."""

    UNKNOWN = 0
    POTS = 1 << 0
    GSM = 1 << 1
    GSM_COMPACT = 1 << 2
    GPRS = 1 << 3
    EDGE = 1 << 4
    UMTS = 1 << 5
    HSDPA = 1 << 6
    HSUPA = 1 << 7
    HSPA = 1 << 8
    HSPA_PLUS = 1 << 9
    CDMA_1XRTT = 1 << 10
    EVDO0 = 1 << 11
    EVDOA = 1 << 12
    EVDOB = 1 << 13
    LTE = 1 << 14
    NR5G = 1 << 15
    LTE_CAT_M = 1 << 16
    LTE_NB_IOT = 1 << 17


class CellType:
    """MMCellType: cell type reported by GetCellInfo."""

    UNKNOWN = 0
    CDMA = 1
    GSM = 2
    UMTS = 3
    TDSCDMA = 4
    LTE = 5
    NR5G = 6


class ModemPortType:
    """MMModemPortType: type of a port listed in the Ports property."""

    UNKNOWN = 1
    NET = 2
    AT = 3
    QCDM = 4
    GPS = 5
    QMI = 6
    MBIM = 7
    AUDIO = 8
    IGNORED = 9
    XMMRPC = 10


class Modem3gppRegistrationState:
    """MMModem3gppRegistrationState: 3GPP network registration state."""

    IDLE = 0
    HOME = 1
    SEARCHING = 2
    DENIED = 3
    UNKNOWN = 4
    ROAMING = 5
    HOME_SMS_ONLY = 6
    ROAMING_SMS_ONLY = 7
    EMERGENCY_ONLY = 8
    HOME_CSFB_NOT_PREFERRED = 9
    ROAMING_CSFB_NOT_PREFERRED = 10
    ATTACHED_RLOS = 11


class Modem3gppPacketServiceState:
    """MMModem3gppPacketServiceState: packet domain attach state."""

    UNKNOWN = 0
    DETACHED = 1
    ATTACHED = 2


class Modem3gppFacility:
    """MMModem3gppFacility: facilities with an enabled lock."""

    NONE = 0
    SIM = 1 << 0
    FIXED_DIALING = 1 << 1
    PH_SIM = 1 << 2
    PH_FSIM = 1 << 3
    NET_PERS = 1 << 4
    NET_SUB_PERS = 1 << 5
    PROVIDER_PERS = 1 << 6
    CORP_PERS = 1 << 7


class Modem3gppNetworkAvailability:
    """MMModem3gppNetworkAvailability: operator status in Scan results."""

    UNKNOWN = 0
    AVAILABLE = 1
    CURRENT = 2
    FORBIDDEN = 3


class Modem3gppUssdSessionState:
    """MMModem3gppUssdSessionState: USSD session state."""

    UNKNOWN = 0
    IDLE = 1
    ACTIVE = 2
    USER_RESPONSE = 3


class Modem3gppSubscriptionState:
    """MMModem3gppSubscriptionState: provisioning status of the subscription."""

    UNKNOWN = 0
    UNPROVISIONED = 1
    PROVISIONED = 2
    OUT_OF_DATA = 3


class Modem3gppEpsUeModeOperation:
    """MMModem3gppEpsUeModeOperation: UE mode of operation for EPS."""

    UNKNOWN = 0
    PS_1 = 1
    PS_2 = 2
    CSPS_1 = 3
    CSPS_2 = 4


class Modem3gppMicoMode:
    """MMModem3gppMicoMode: 5G Mobile Initiated Connection Only mode."""

    UNKNOWN = 0
    UNSUPPORTED = 1
    DISABLED = 2
    ENABLED = 3


class Modem3gppDrxCycle:
    """MMModem3gppDrxCycle: 5G discontinuous reception cycle length."""

    UNKNOWN = 0
    UNSUPPORTED = 1
    CYCLE_32 = 2
    CYCLE_64 = 3
    CYCLE_128 = 4
    CYCLE_256 = 5


class NetworkError:
    """MMNetworkError: 3GPP network rejection cause.

    Partial values ofono2mm uses; see ModemManager-enums.h for the full list.
    """

    NONE = 0


class ProfileId:
    """Special 3GPP connection profile IDs (MM_3GPP_PROFILE_ID_*)."""

    UNKNOWN = -1


class CallState:
    """MMCallState: state of a voice call."""

    UNKNOWN = 0
    DIALING = 1
    RINGING_OUT = 2
    RINGING_IN = 3
    ACTIVE = 4
    HELD = 5
    WAITING = 6
    TERMINATED = 7


class CallStateReason:
    """MMCallStateReason: why a call changed state."""

    UNKNOWN = 0
    OUTGOING_STARTED = 1
    INCOMING_NEW = 2
    ACCEPTED = 3
    TERMINATED = 4
    REFUSED_OR_BUSY = 5
    ERROR = 6
    AUDIO_SETUP_FAILED = 7
    TRANSFERRED = 8
    DEFLECTED = 9


class CallDirection:
    """MMCallDirection: direction of a voice call."""

    UNKNOWN = 0
    INCOMING = 1
    OUTGOING = 2


class BearerIpMethod:
    """MMBearerIpMethod: how IP configuration is obtained for a bearer."""

    UNKNOWN = 0
    PPP = 1
    STATIC = 2
    DHCP = 3


class BearerIpFamily:
    """MMBearerIpFamily: IP families a bearer may use."""

    NONE = 0
    IPV4 = 1 << 0
    IPV6 = 1 << 1
    IPV4V6 = 1 << 2
    NON_IP = 1 << 3


class BearerAllowedAuth:
    """MMBearerAllowedAuth: authentication methods allowed for a bearer."""

    UNKNOWN = 0
    NONE = 1 << 0
    PAP = 1 << 1
    CHAP = 1 << 2
    MSCHAP = 1 << 3
    MSCHAPV2 = 1 << 4
    EAP = 1 << 5


class BearerApnType:
    """MMBearerApnType: purposes an APN is used for."""

    NONE = 0
    INITIAL = 1 << 0
    DEFAULT = 1 << 1
    IMS = 1 << 2
    MMS = 1 << 3
    MANAGEMENT = 1 << 4
    VOICE = 1 << 5
    EMERGENCY = 1 << 6
    PRIVATE = 1 << 7
    PURCHASE = 1 << 8
    VIDEO_SHARE = 1 << 9
    LOCAL = 1 << 10
    APP = 1 << 11
    XCAP = 1 << 12
    TETHERING = 1 << 13


class BearerRoamingAllowance:
    """MMBearerRoamingAllowance: networks a bearer may connect through."""

    NONE = 0
    HOME = 1 << 0
    PARTNER = 1 << 1
    NON_PARTNER = 1 << 2


class BearerAccessTypePreference:
    """MMBearerAccessTypePreference: 3GPP vs non-3GPP (e.g. WLAN) access preference."""

    NONE = 0
    THREEGPP_ONLY = 1
    THREEGPP_PREFERRED = 2
    NON_THREEGPP_ONLY = 3


class BearerType:
    """MMBearerType: kind of bearer."""

    UNKNOWN = 0
    DEFAULT = 1
    DEFAULT_ATTACH = 2
    DEDICATED = 3


class BearerProfileSource:
    """MMBearerProfileSource: who created a connection profile."""

    UNKNOWN = 0
    ADMIN = 1
    USER = 2
    OPERATOR = 3
    MODEM = 4
    DEVICE = 5


class SmsState:
    """MMSmsState: state of an SMS message."""

    UNKNOWN = 0
    STORED = 1
    RECEIVING = 2
    RECEIVED = 3
    SENDING = 4
    SENT = 5


class SmsPduType:
    """MMSmsPduType: PDU type of an SMS message."""

    UNKNOWN = 0
    DELIVER = 1
    SUBMIT = 2
    STATUS_REPORT = 3
    CDMA_DELIVER = 32
    CDMA_SUBMIT = 33
    CDMA_CANCELLATION = 34
    CDMA_DELIVERY_ACKNOWLEDGEMENT = 35
    CDMA_USER_ACKNOWLEDGEMENT = 36
    CDMA_READ_ACKNOWLEDGEMENT = 37


class SmsStorage:
    """MMSmsStorage: where an SMS message is stored."""

    UNKNOWN = 0
    SM = 1
    ME = 2
    MT = 3
    SR = 4
    BM = 5
    TA = 6


class SmsValidityType:
    """MMSmsValidityType: how the SMS validity period is expressed."""

    UNKNOWN = 0
    RELATIVE = 1
    ABSOLUTE = 2
    ENHANCED = 3


class SmsDeliveryState:
    """MMSmsDeliveryState: delivery state from an SMS status report.

    Partial values ofono2mm uses plus UNKNOWN; see ModemManager-enums.h for
    the full list of temporary/permanent error codes.
    """

    COMPLETED_RECEIVED = 0x00
    COMPLETED_FORWARDED_UNCONFIRMED = 0x01
    COMPLETED_REPLACED_BY_SC = 0x02
    UNKNOWN = 0x100


class SmsCdmaTeleserviceId:
    """MMSmsCdmaTeleserviceId: CDMA SMS teleservice."""

    UNKNOWN = 0x0000
    CMT91 = 0x1000
    WPT = 0x1001
    WMT = 0x1002
    VMN = 0x1003
    WAP = 0x1004
    WEMT = 0x1005
    SCPT = 0x1006
    CATPT = 0x1007


class SmsCdmaServiceCategory:
    """MMSmsCdmaServiceCategory: CDMA SMS service category.

    Partial values ofono2mm uses; see ModemManager-enums.h for the full list.
    """

    UNKNOWN = 0x0000


class SmsClass:
    """Special 3GPP SMS message class values (-1..3 in ModemManager)."""

    # Class not available or not used (e.g. 3GPP2/CDMA messages)
    UNKNOWN = -1


class CbmState:
    """MMCbmState: state of a cell broadcast message."""

    UNKNOWN = 0
    RECEIVING = 1
    RECEIVED = 2


class SimType:
    """MMSimType: physical SIM or eSIM."""

    UNKNOWN = 0
    PHYSICAL = 1
    ESIM = 2


class SimEsimStatus:
    """MMSimEsimStatus: whether an eSIM has profiles installed."""

    UNKNOWN = 0
    NO_PROFILES = 1
    WITH_PROFILES = 2


class SimRemovability:
    """MMSimRemovability: whether the SIM can be removed."""

    UNKNOWN = 0
    REMOVABLE = 1
    NOT_REMOVABLE = 2


class ModemLocationSource:
    """MMModemLocationSource: location sources (also the Location dict keys)."""

    NONE = 0
    THREEGPP_LAC_CI = 1 << 0
    GPS_RAW = 1 << 1
    GPS_NMEA = 1 << 2
    CDMA_BS = 1 << 3
    GPS_UNMANAGED = 1 << 4
    AGPS_MSA = 1 << 5
    AGPS_MSB = 1 << 6


class ModemLocationAssistanceDataType:
    """MMModemLocationAssistanceDataType: supported assistance data types."""

    NONE = 0
    XTRA = 1 << 0


class ModemCdmaActivationState:
    """MMModemCdmaActivationState: CDMA account activation state."""

    UNKNOWN = 0
    NOT_ACTIVATED = 1
    ACTIVATING = 2
    PARTIALLY_ACTIVATED = 3
    ACTIVATED = 4


class ModemCdmaRegistrationState:
    """MMModemCdmaRegistrationState: CDMA1x / EV-DO registration state."""

    UNKNOWN = 0
    REGISTERED = 1
    HOME = 2
    ROAMING = 3


class OmaFeature:
    """MMOmaFeature: OMA device management features."""

    NONE = 0
    DEVICE_PROVISIONING = 1 << 0
    PRL_UPDATE = 1 << 1
    HANDS_FREE_ACTIVATION = 1 << 2


class OmaSessionType:
    """MMOmaSessionType: type of OMA device management session."""

    UNKNOWN = 0
    CLIENT_INITIATED_DEVICE_CONFIGURE = 10
    CLIENT_INITIATED_PRL_UPDATE = 11
    CLIENT_INITIATED_HANDS_FREE_ACTIVATION = 12
    NETWORK_INITIATED_DEVICE_CONFIGURE = 20
    NETWORK_INITIATED_PRL_UPDATE = 21
    DEVICE_INITIATED_PRL_UPDATE = 30
    DEVICE_INITIATED_HANDS_FREE_ACTIVATION = 31


class OmaSessionState:
    """MMOmaSessionState: state of an OMA device management session."""

    FAILED = -1
    UNKNOWN = 0
    STARTED = 1
    RETRYING = 2
    CONNECTING = 3
    CONNECTED = 4
    AUTHENTICATED = 5
    MDN_DOWNLOADED = 10
    MSID_DOWNLOADED = 11
    PRL_DOWNLOADED = 12
    MIP_PROFILE_DOWNLOADED = 13
    COMPLETED = 20


class FirmwareImageType:
    """MMFirmwareImageType: type of a firmware image."""

    UNKNOWN = 0
    GENERIC = 1
    GOBI = 2


class ModemFirmwareUpdateMethod:
    """MMModemFirmwareUpdateMethod: supported firmware update methods."""

    NONE = 0
    FASTBOOT = 1 << 0
    QMI_PDC = 1 << 1
    MBIM_QDU = 1 << 2
    FIREHOSE = 1 << 3
    SAHARA = 1 << 4
    DFOTA = 1 << 5
    CINTERION_FDL = 1 << 6


class ContextProtocol:
    """ofono2mm-specific value for the SetProtocol method and Protocol property."""

    IP = 1
    DUAL = 2


MM_MODEM_BAND_UNKNOWN = 0
# GSM/UMTS bands
MM_MODEM_BAND_EGSM    = 1
MM_MODEM_BAND_DCS     = 2
MM_MODEM_BAND_PCS     = 3
MM_MODEM_BAND_G850    = 4
MM_MODEM_BAND_UTRAN_1 = 5
MM_MODEM_BAND_UTRAN_3 = 6
MM_MODEM_BAND_UTRAN_4 = 7
MM_MODEM_BAND_UTRAN_6 = 8
MM_MODEM_BAND_UTRAN_5 = 9
MM_MODEM_BAND_UTRAN_8 = 10
MM_MODEM_BAND_UTRAN_9 = 11
MM_MODEM_BAND_UTRAN_2 = 12
MM_MODEM_BAND_UTRAN_7 = 13
MM_MODEM_BAND_G450    = 14
MM_MODEM_BAND_G480    = 15
MM_MODEM_BAND_G750    = 16
MM_MODEM_BAND_G380    = 17
MM_MODEM_BAND_G410    = 18
MM_MODEM_BAND_G710    = 19
MM_MODEM_BAND_G810    = 20
# LTE bands
MM_MODEM_BAND_EUTRAN_1  = 31
MM_MODEM_BAND_EUTRAN_2  = 32
MM_MODEM_BAND_EUTRAN_3  = 33
MM_MODEM_BAND_EUTRAN_4  = 34
MM_MODEM_BAND_EUTRAN_5  = 35
MM_MODEM_BAND_EUTRAN_6  = 36
MM_MODEM_BAND_EUTRAN_7  = 37
MM_MODEM_BAND_EUTRAN_8  = 38
MM_MODEM_BAND_EUTRAN_9  = 39
MM_MODEM_BAND_EUTRAN_10 = 40
MM_MODEM_BAND_EUTRAN_11 = 41
MM_MODEM_BAND_EUTRAN_12 = 42
MM_MODEM_BAND_EUTRAN_13 = 43
MM_MODEM_BAND_EUTRAN_14 = 44
MM_MODEM_BAND_EUTRAN_17 = 47
MM_MODEM_BAND_EUTRAN_18 = 48
MM_MODEM_BAND_EUTRAN_19 = 49
MM_MODEM_BAND_EUTRAN_20 = 50
MM_MODEM_BAND_EUTRAN_21 = 51
MM_MODEM_BAND_EUTRAN_22 = 52
MM_MODEM_BAND_EUTRAN_23 = 53
MM_MODEM_BAND_EUTRAN_24 = 54
MM_MODEM_BAND_EUTRAN_25 = 55
MM_MODEM_BAND_EUTRAN_26 = 56
MM_MODEM_BAND_EUTRAN_27 = 57
MM_MODEM_BAND_EUTRAN_28 = 58
MM_MODEM_BAND_EUTRAN_29 = 59
MM_MODEM_BAND_EUTRAN_30 = 60
MM_MODEM_BAND_EUTRAN_31 = 61
MM_MODEM_BAND_EUTRAN_32 = 62
MM_MODEM_BAND_EUTRAN_33 = 63
MM_MODEM_BAND_EUTRAN_34 = 64
MM_MODEM_BAND_EUTRAN_35 = 65
MM_MODEM_BAND_EUTRAN_36 = 66
MM_MODEM_BAND_EUTRAN_37 = 67
MM_MODEM_BAND_EUTRAN_38 = 68
MM_MODEM_BAND_EUTRAN_39 = 69
MM_MODEM_BAND_EUTRAN_40 = 70
MM_MODEM_BAND_EUTRAN_41 = 71
MM_MODEM_BAND_EUTRAN_42 = 72
MM_MODEM_BAND_EUTRAN_43 = 73
MM_MODEM_BAND_EUTRAN_44 = 74
MM_MODEM_BAND_EUTRAN_45 = 75
MM_MODEM_BAND_EUTRAN_46 = 76
MM_MODEM_BAND_EUTRAN_47 = 77
MM_MODEM_BAND_EUTRAN_48 = 78
MM_MODEM_BAND_EUTRAN_49 = 79
MM_MODEM_BAND_EUTRAN_50 = 80
MM_MODEM_BAND_EUTRAN_51 = 81
MM_MODEM_BAND_EUTRAN_52 = 82
MM_MODEM_BAND_EUTRAN_53 = 83
MM_MODEM_BAND_EUTRAN_54 = 84
MM_MODEM_BAND_EUTRAN_55 = 85
MM_MODEM_BAND_EUTRAN_56 = 86
MM_MODEM_BAND_EUTRAN_57 = 87
MM_MODEM_BAND_EUTRAN_58 = 88
MM_MODEM_BAND_EUTRAN_59 = 89
MM_MODEM_BAND_EUTRAN_60 = 90
MM_MODEM_BAND_EUTRAN_61 = 91
MM_MODEM_BAND_EUTRAN_62 = 92
MM_MODEM_BAND_EUTRAN_63 = 93
MM_MODEM_BAND_EUTRAN_64 = 94
MM_MODEM_BAND_EUTRAN_65 = 95
MM_MODEM_BAND_EUTRAN_66 = 96
MM_MODEM_BAND_EUTRAN_67 = 97
MM_MODEM_BAND_EUTRAN_68 = 98
MM_MODEM_BAND_EUTRAN_69 = 99
MM_MODEM_BAND_EUTRAN_70 = 100
MM_MODEM_BAND_EUTRAN_71 = 101
MM_MODEM_BAND_EUTRAN_85 = 115
# CDMA Band Classes (see 3GPP2 C.S0057-C)
MM_MODEM_BAND_CDMA_BC0  = 128
MM_MODEM_BAND_CDMA_BC1  = 129
MM_MODEM_BAND_CDMA_BC2  = 130
MM_MODEM_BAND_CDMA_BC3  = 131
MM_MODEM_BAND_CDMA_BC4  = 132
MM_MODEM_BAND_CDMA_BC5  = 134
MM_MODEM_BAND_CDMA_BC6  = 135
MM_MODEM_BAND_CDMA_BC7  = 136
MM_MODEM_BAND_CDMA_BC8  = 137
MM_MODEM_BAND_CDMA_BC9  = 138
MM_MODEM_BAND_CDMA_BC10 = 139
MM_MODEM_BAND_CDMA_BC11 = 140
MM_MODEM_BAND_CDMA_BC12 = 141
MM_MODEM_BAND_CDMA_BC13 = 142
MM_MODEM_BAND_CDMA_BC14 = 143
MM_MODEM_BAND_CDMA_BC15 = 144
MM_MODEM_BAND_CDMA_BC16 = 145
MM_MODEM_BAND_CDMA_BC17 = 146
MM_MODEM_BAND_CDMA_BC18 = 147
MM_MODEM_BAND_CDMA_BC19 = 148
# Additional UMTS bands
#  15-18 reserved
#  23-24 reserved
#  27-31 reserved
MM_MODEM_BAND_UTRAN_10 = 210
MM_MODEM_BAND_UTRAN_11 = 211
MM_MODEM_BAND_UTRAN_12 = 212
MM_MODEM_BAND_UTRAN_13 = 213
MM_MODEM_BAND_UTRAN_14 = 214
MM_MODEM_BAND_UTRAN_19 = 219
MM_MODEM_BAND_UTRAN_20 = 220
MM_MODEM_BAND_UTRAN_21 = 221
MM_MODEM_BAND_UTRAN_22 = 222
MM_MODEM_BAND_UTRAN_25 = 225
MM_MODEM_BAND_UTRAN_26 = 226
MM_MODEM_BAND_UTRAN_32 = 232
# All/Any
MM_MODEM_BAND_ANY = 256
# NR5G bands
MM_MODEM_BAND_NGRAN_1 = 301
MM_MODEM_BAND_NGRAN_2 = 302
MM_MODEM_BAND_NGRAN_3 = 303
MM_MODEM_BAND_NGRAN_5 = 305
MM_MODEM_BAND_NGRAN_7 = 307
MM_MODEM_BAND_NGRAN_8 = 308
MM_MODEM_BAND_NGRAN_12 = 312
MM_MODEM_BAND_NGRAN_13 = 313
MM_MODEM_BAND_NGRAN_14 = 314
MM_MODEM_BAND_NGRAN_18 = 318
MM_MODEM_BAND_NGRAN_20 = 320
MM_MODEM_BAND_NGRAN_25 = 325
MM_MODEM_BAND_NGRAN_26 = 326
MM_MODEM_BAND_NGRAN_28 = 328
MM_MODEM_BAND_NGRAN_29 = 329
MM_MODEM_BAND_NGRAN_30 = 330
MM_MODEM_BAND_NGRAN_34 = 334
MM_MODEM_BAND_NGRAN_38 = 338
MM_MODEM_BAND_NGRAN_39 = 339
MM_MODEM_BAND_NGRAN_40 = 340
MM_MODEM_BAND_NGRAN_41 = 341
MM_MODEM_BAND_NGRAN_48 = 348
MM_MODEM_BAND_NGRAN_50 = 350
MM_MODEM_BAND_NGRAN_51 = 351
MM_MODEM_BAND_NGRAN_53 = 353
MM_MODEM_BAND_NGRAN_65 = 365
MM_MODEM_BAND_NGRAN_66 = 366
MM_MODEM_BAND_NGRAN_67 = 367
MM_MODEM_BAND_NGRAN_70 = 370
MM_MODEM_BAND_NGRAN_71 = 371
MM_MODEM_BAND_NGRAN_74 = 374
MM_MODEM_BAND_NGRAN_75 = 375
MM_MODEM_BAND_NGRAN_76 = 376
MM_MODEM_BAND_NGRAN_77 = 377
MM_MODEM_BAND_NGRAN_78 = 378
MM_MODEM_BAND_NGRAN_79 = 379
MM_MODEM_BAND_NGRAN_80 = 380
MM_MODEM_BAND_NGRAN_81 = 381
MM_MODEM_BAND_NGRAN_82 = 382
MM_MODEM_BAND_NGRAN_83 = 383
MM_MODEM_BAND_NGRAN_84 = 384
MM_MODEM_BAND_NGRAN_86 = 386
MM_MODEM_BAND_NGRAN_89 = 389
MM_MODEM_BAND_NGRAN_90 = 390
MM_MODEM_BAND_NGRAN_91 = 391
MM_MODEM_BAND_NGRAN_92 = 392
MM_MODEM_BAND_NGRAN_93 = 393
MM_MODEM_BAND_NGRAN_94 = 394
MM_MODEM_BAND_NGRAN_95 = 395
MM_MODEM_BAND_NGRAN_257 = 557
MM_MODEM_BAND_NGRAN_258 = 558
MM_MODEM_BAND_NGRAN_260 = 560
MM_MODEM_BAND_NGRAN_261 = 561

_BANDS = [
    # Enum value              Byte index   Bit index
    # Bit index starts at 0 from the LSB
    # 2G
    [MM_MODEM_BAND_G850,      3,           7],
    [MM_MODEM_BAND_EGSM,      3,           1],
    [MM_MODEM_BAND_DCS,       3,           3],
    [MM_MODEM_BAND_PCS,       3,           4],
    # 3G
    [MM_MODEM_BAND_UTRAN_2,   7,           0],
    [MM_MODEM_BAND_UTRAN_8,   7,           7],
    # 4G
    [MM_MODEM_BAND_EUTRAN_1,  11,          0],
    [MM_MODEM_BAND_EUTRAN_2,  11,          1],
    [MM_MODEM_BAND_EUTRAN_3,  11,          2],
    [MM_MODEM_BAND_EUTRAN_4,  11,          3],
    [MM_MODEM_BAND_EUTRAN_5,  11,          4],
    [MM_MODEM_BAND_EUTRAN_6,  11,          5],
    [MM_MODEM_BAND_EUTRAN_7,  11,          6],
    [MM_MODEM_BAND_EUTRAN_8,  11,          7],
    [MM_MODEM_BAND_EUTRAN_9,  10,          0],
    [MM_MODEM_BAND_EUTRAN_10, 10,          1],
    [MM_MODEM_BAND_EUTRAN_11, 10,          2],
    [MM_MODEM_BAND_EUTRAN_12, 10,          3],
    [MM_MODEM_BAND_EUTRAN_13, 10,          4],
    [MM_MODEM_BAND_EUTRAN_14, 10,          5],

    # These aren't actually defined by ModemManager, but technically
    # they do exist. They are not really used in practice, but hey, if
    # I ever get around to implementing them in the modem, they're here.
    # [MM_MODEM_BAND_EUTRAN_15, 10,          6],
    # [MM_MODEM_BAND_EUTRAN_16, 10,          7],
    [MM_MODEM_BAND_EUTRAN_17, 9,           0],
    [MM_MODEM_BAND_EUTRAN_18, 9,           1],
    [MM_MODEM_BAND_EUTRAN_19, 9,           2],
    [MM_MODEM_BAND_EUTRAN_20, 9,           3],
    [MM_MODEM_BAND_EUTRAN_21, 9,           4],
    [MM_MODEM_BAND_EUTRAN_22, 9,           5],
    [MM_MODEM_BAND_EUTRAN_23, 9,           6],
    [MM_MODEM_BAND_EUTRAN_24, 9,           7],
    [MM_MODEM_BAND_EUTRAN_25, 8,           0],
    [MM_MODEM_BAND_EUTRAN_26, 8,           1],
    [MM_MODEM_BAND_EUTRAN_27, 8,           2],
    [MM_MODEM_BAND_EUTRAN_28, 8,           3],
    [MM_MODEM_BAND_EUTRAN_29, 8,           4],
    [MM_MODEM_BAND_EUTRAN_30, 8,           5],
    [MM_MODEM_BAND_EUTRAN_31, 8,           6],
    [MM_MODEM_BAND_EUTRAN_32, 8,           7],
    [MM_MODEM_BAND_EUTRAN_33, 15,          0],
    [MM_MODEM_BAND_EUTRAN_34, 15,          1],
    [MM_MODEM_BAND_EUTRAN_35, 15,          2],
    [MM_MODEM_BAND_EUTRAN_36, 15,          3],
    [MM_MODEM_BAND_EUTRAN_37, 15,          4],
    [MM_MODEM_BAND_EUTRAN_38, 15,          5],
    [MM_MODEM_BAND_EUTRAN_39, 15,          6],
    [MM_MODEM_BAND_EUTRAN_40, 15,          7],
    [MM_MODEM_BAND_EUTRAN_41, 14,          0],
    [MM_MODEM_BAND_EUTRAN_42, 14,          1],
    [MM_MODEM_BAND_EUTRAN_43, 14,          2],
    [MM_MODEM_BAND_EUTRAN_44, 14,          3],
    [MM_MODEM_BAND_EUTRAN_45, 14,          4],
    [MM_MODEM_BAND_EUTRAN_46, 14,          5],
    [MM_MODEM_BAND_EUTRAN_47, 14,          6],
    [MM_MODEM_BAND_EUTRAN_48, 14,          7],
    [MM_MODEM_BAND_EUTRAN_49, 13,          0],
    [MM_MODEM_BAND_EUTRAN_50, 13,          1],
    [MM_MODEM_BAND_EUTRAN_51, 13,          2],
    [MM_MODEM_BAND_EUTRAN_52, 13,          3],
    [MM_MODEM_BAND_EUTRAN_53, 13,          4],
    [MM_MODEM_BAND_EUTRAN_54, 13,          5],
    [MM_MODEM_BAND_EUTRAN_55, 13,          6],
    [MM_MODEM_BAND_EUTRAN_56, 13,          7],
    [MM_MODEM_BAND_EUTRAN_57, 12,          0],
    [MM_MODEM_BAND_EUTRAN_58, 12,          1],
    [MM_MODEM_BAND_EUTRAN_59, 12,          2],
    [MM_MODEM_BAND_EUTRAN_60, 12,          3],
    [MM_MODEM_BAND_EUTRAN_61, 12,          4],
    [MM_MODEM_BAND_EUTRAN_62, 12,          5],
    [MM_MODEM_BAND_EUTRAN_63, 12,          6],
    [MM_MODEM_BAND_EUTRAN_64, 12,          7],
    [MM_MODEM_BAND_EUTRAN_65, 19,          0],
    [MM_MODEM_BAND_EUTRAN_66, 19,          1],
    # 5G
    [MM_MODEM_BAND_NGRAN_1,   23,          0],
    [MM_MODEM_BAND_NGRAN_2,   23,          1],
    [MM_MODEM_BAND_NGRAN_3,   23,          2],
    # [MM_MODEM_BAND_NGRAN_4,   23,          3],
    [MM_MODEM_BAND_NGRAN_5,   23,          4],
    # [MM_MODEM_BAND_NGRAN_6,   23,          5],
    [MM_MODEM_BAND_NGRAN_7,   23,          6],
    [MM_MODEM_BAND_NGRAN_8,   23,          7],
    # [MM_MODEM_BAND_NGRAN_9,   22,          0],
    # [MM_MODEM_BAND_NGRAN_10,  22,          1],
    # [MM_MODEM_BAND_NGRAN_11,  22,          2],
    [MM_MODEM_BAND_NGRAN_12,  22,          3],
    [MM_MODEM_BAND_NGRAN_13,  22,          4],
    [MM_MODEM_BAND_NGRAN_14,  22,          5],
    # [MM_MODEM_BAND_NGRAN_15,  22,          6],
    # [MM_MODEM_BAND_NGRAN_16,  22,          7],
    # [MM_MODEM_BAND_NGRAN_17, 21,          0],
    [MM_MODEM_BAND_NGRAN_18,  21,          1],
    # [MM_MODEM_BAND_NGRAN_19, 21,          2],
    [MM_MODEM_BAND_NGRAN_20, 21,          3],
    # [MM_MODEM_BAND_NGRAN_21, 21,          4],
    # [MM_MODEM_BAND_NGRAN_22, 21,          5],
    # [MM_MODEM_BAND_NGRAN_23, 21,          6],
    # [MM_MODEM_BAND_NGRAN_24, 21,          7],
    [MM_MODEM_BAND_NGRAN_25, 20,          0],
    [MM_MODEM_BAND_NGRAN_26, 20,          1],
    # [MM_MODEM_BAND_NGRAN_27, 20,          2],
    [MM_MODEM_BAND_NGRAN_28, 20,          3],
    [MM_MODEM_BAND_NGRAN_29, 20,          4],
    [MM_MODEM_BAND_NGRAN_30, 20,          5],
    # [MM_MODEM_BAND_NGRAN_31, 20,          6],
    # [MM_MODEM_BAND_NGRAN_32, 20,          7],
    # [MM_MODEM_BAND_NGRAN_33, 27,          0],
    [MM_MODEM_BAND_NGRAN_34, 27,          1],
    # [MM_MODEM_BAND_NGRAN_35, 27,          2],
    # [MM_MODEM_BAND_NGRAN_36, 27,          3],
    # [MM_MODEM_BAND_NGRAN_37, 27,          4],
    [MM_MODEM_BAND_NGRAN_38, 27,          5],
    [MM_MODEM_BAND_NGRAN_39, 27,          6],
    [MM_MODEM_BAND_NGRAN_40, 27,          7],
    [MM_MODEM_BAND_NGRAN_41, 26,          0],
    # [MM_MODEM_BAND_NGRAN_42,  26,          1],
    # [MM_MODEM_BAND_NGRAN_43,  26,          2],
    # [MM_MODEM_BAND_NGRAN_44,  26,          3],
    # [MM_MODEM_BAND_NGRAN_45,  26,          4],
    # [MM_MODEM_BAND_NGRAN_46,  26,          5],
    # [MM_MODEM_BAND_NGRAN_47,  26,          6],
    [MM_MODEM_BAND_NGRAN_48,  26,          7],
    # [MM_MODEM_BAND_NGRAN_49,  25,          0],
    [MM_MODEM_BAND_NGRAN_50,  25,          1],
    [MM_MODEM_BAND_NGRAN_51,  25,          2],
    # [MM_MODEM_BAND_NGRAN_52,  25,          3],
    [MM_MODEM_BAND_NGRAN_53,  25,          4],
    # [MM_MODEM_BAND_NGRAN_54,  25,          5],
    # [MM_MODEM_BAND_NGRAN_55,  25,          6],
    # [MM_MODEM_BAND_NGRAN_56,  25,          7],
    # [MM_MODEM_BAND_NGRAN_57,  24,          0],
    # [MM_MODEM_BAND_NGRAN_58,  24,          1],
    # [MM_MODEM_BAND_NGRAN_59,  24,          2],
    # [MM_MODEM_BAND_NGRAN_60,  24,          3],
    # [MM_MODEM_BAND_NGRAN_61,  24,          4],
    # [MM_MODEM_BAND_NGRAN_62,  24,          5],
    # [MM_MODEM_BAND_NGRAN_63,  24,          6],
    # [MM_MODEM_BAND_NGRAN_64,  24,          7],
    [MM_MODEM_BAND_NGRAN_65,  31,          0],
    [MM_MODEM_BAND_NGRAN_66,  31,          1],
    [MM_MODEM_BAND_NGRAN_67,  31,          2],
    # [MM_MODEM_BAND_NGRAN_68,  31,          3],
    # [MM_MODEM_BAND_NGRAN_69,  31,          4],
    [MM_MODEM_BAND_NGRAN_70,  31,          5],
    [MM_MODEM_BAND_NGRAN_71,  31,          6],
    # [MM_MODEM_BAND_NGRAN_72,  31,          7],
    # [MM_MODEM_BAND_NGRAN_73,  30,          0],
    [MM_MODEM_BAND_NGRAN_74,  30,          1],
    [MM_MODEM_BAND_NGRAN_75,  30,          2],
    [MM_MODEM_BAND_NGRAN_76,  30,          3],
    [MM_MODEM_BAND_NGRAN_77,  30,          4],
    [MM_MODEM_BAND_NGRAN_78,  30,          5],
    # TODO: there are more bands after this but we don't need them for now
]
