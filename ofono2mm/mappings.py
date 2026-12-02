"""Lookup tables translating oFono property values into ModemManager values.

Each table maps the string oFono reports to the matching constant from
ofono2mm.types. Callers use dict.get() with an explicit fallback (or an ``in``
check) so values oFono reports that aren't in the table still behave sensibly.
"""

from ofono2mm.types import (BearerAllowedAuth, BearerIpMethod, CallDirection,
                            CallState, CallStateReason, CellType, ContextProtocol,
                            Modem3gppNetworkAvailability, Modem3gppPacketServiceState,
                            Modem3gppRegistrationState, Modem3gppUssdSessionState,
                            ModemAccessTechnology, ModemCapability, ModemLock,
                            ModemMode, ModemState)

# org.ofono.ConnectionContext "AuthenticationMethod" -> bearer "allowed-auth".
# Anything else (e.g. an empty string) maps to BearerAllowedAuth.UNKNOWN.
OFONO_AUTH_METHOD_TO_MM = {
    'none': BearerAllowedAuth.NONE,
    'pap': BearerAllowedAuth.PAP,
    'chap': BearerAllowedAuth.CHAP,
}

# org.ofono.ConnectionContext "Settings"/"IPv6.Settings" "Method" -> bearer IP "method".
OFONO_IP_METHOD_TO_MM = {
    'static': BearerIpMethod.STATIC,
    'dhcp': BearerIpMethod.DHCP,
}

# org.ofono.NetworkRegistration "Technology" (and NetworkOperator "Technologies")
# -> ModemManager access technology.
OFONO_TECHNOLOGY_TO_ACCESS_TECHNOLOGY = {
    'nr': ModemAccessTechnology.NR5G,
    'lte': ModemAccessTechnology.LTE,
    'hspap': ModemAccessTechnology.HSPA_PLUS,
    'hspa': ModemAccessTechnology.HSPA,
    'hsupa': ModemAccessTechnology.HSUPA,
    'hsdpa': ModemAccessTechnology.HSDPA,
    'umts': ModemAccessTechnology.UMTS,
    'edge': ModemAccessTechnology.EDGE,
    'gprs': ModemAccessTechnology.GPRS,
    'gsm': ModemAccessTechnology.GSM,
}

# org.ofono.NetworkRegistration "Technology" -> cell type reported by GetCellInfo.
OFONO_TECHNOLOGY_TO_CELL_TYPE = {
    'nr': CellType.NR5G,
    'lte': CellType.LTE,
    'hspap': CellType.UMTS,
    'hspa': CellType.UMTS,
    'hsupa': CellType.UMTS,
    'hsdpa': CellType.UMTS,
    'umts': CellType.UMTS,
    'edge': CellType.GSM,
    'gprs': CellType.GSM,
    'gsm': CellType.GSM,
}

# org.ofono.RadioSettings "AvailableTechnologies" -> modem capability.
OFONO_RADIO_TECHNOLOGY_TO_CAPABILITY = {
    'gsm': ModemCapability.GSM_UMTS,
    'umts': ModemCapability.GSM_UMTS,
    'lte': ModemCapability.LTE,
    'nr': ModemCapability.NR5G,
}

# org.ofono.RadioSettings "AvailableTechnologies"/"TechnologyPreference" -> modem mode.
OFONO_RADIO_TECHNOLOGY_TO_MODEM_MODE = {
    'gsm': ModemMode.MODE_2G,
    'umts': ModemMode.MODE_3G,
    'lte': ModemMode.MODE_4G,
    'nr': ModemMode.MODE_5G,
}

# org.ofono.NetworkRegistration "Status" -> overall modem state.
# Any other status means the modem is enabled but not registered.
OFONO_REGISTRATION_STATUS_TO_MODEM_STATE = {
    'registered': ModemState.REGISTERED,
    'roaming': ModemState.REGISTERED,
    'searching': ModemState.SEARCHING,
}

# org.ofono.NetworkRegistration "Status" -> 3GPP registration state.
OFONO_REGISTRATION_STATUS_TO_3GPP = {
    'unregistered': Modem3gppRegistrationState.IDLE,
    'registered': Modem3gppRegistrationState.HOME,
    'searching': Modem3gppRegistrationState.SEARCHING,
    'denied': Modem3gppRegistrationState.DENIED,
    'unknown': Modem3gppRegistrationState.UNKNOWN,
    'roaming': Modem3gppRegistrationState.ROAMING,
}

# org.ofono.NetworkRegistration "Status" -> 3GPP packet service state.
OFONO_REGISTRATION_STATUS_TO_PACKET_SERVICE = {
    'unregistered': Modem3gppPacketServiceState.DETACHED,
    'registered': Modem3gppPacketServiceState.ATTACHED,
    'searching': Modem3gppPacketServiceState.UNKNOWN,
    'denied': Modem3gppPacketServiceState.UNKNOWN,
    'unknown': Modem3gppPacketServiceState.UNKNOWN,
    'roaming': Modem3gppPacketServiceState.ATTACHED,
}

# org.ofono.NetworkOperator "Status" -> network availability in Scan results.
OFONO_OPERATOR_STATUS_TO_MM = {
    'unknown': Modem3gppNetworkAvailability.UNKNOWN,
    'available': Modem3gppNetworkAvailability.AVAILABLE,
    'current': Modem3gppNetworkAvailability.CURRENT,
    'forbidden': Modem3gppNetworkAvailability.FORBIDDEN,
}

# org.ofono.SimManager "Retries" keys -> lock type used as UnlockRetries keys.
OFONO_SIM_RETRY_TO_MODEM_LOCK = {
    'pin': ModemLock.SIM_PIN,
    'pin2': ModemLock.SIM_PIN2,
    'puk': ModemLock.SIM_PUK,
    'puk2': ModemLock.SIM_PUK2,
    'service': ModemLock.PH_SP_PIN,
    'servicepuk': ModemLock.PH_SP_PUK,
    'network': ModemLock.PH_NET_PIN,
    'networkpuk': ModemLock.PH_NET_PUK,
    'corp': ModemLock.PH_CORP_PIN,
    'corppuk': ModemLock.PH_CORP_PUK,
    'netsub': ModemLock.PH_NETSUB_PIN,
    'netsubpuk': ModemLock.PH_NETSUB_PUK,
}

# org.ofono.SupplementaryServices "State" -> USSD session state.
# Anything else maps to Modem3gppUssdSessionState.UNKNOWN.
OFONO_USSD_STATE_TO_MM = {
    'idle': Modem3gppUssdSessionState.IDLE,
    'active': Modem3gppUssdSessionState.ACTIVE,
    'user-response': Modem3gppUssdSessionState.USER_RESPONSE,
}

# org.ofono.VoiceCall "State" when a call first appears
# -> (call state, state reason, direction).
OFONO_NEW_CALL_STATE_TO_MM = {
    'incoming': (CallState.RINGING_IN, CallStateReason.INCOMING_NEW, CallDirection.INCOMING),
    'dialing': (CallState.RINGING_OUT, CallStateReason.UNKNOWN, CallDirection.OUTGOING),
    'alerting': (CallState.RINGING_OUT, CallStateReason.OUTGOING_STARTED, CallDirection.OUTGOING),
}

# org.ofono.VoiceCall "State" changes on an existing call -> (call state, state reason).
# Other states (e.g. "held") leave the call state unchanged.
OFONO_CALL_STATE_TO_MM = {
    'active': (CallState.ACTIVE, CallStateReason.ACCEPTED),
    'alerting': (CallState.RINGING_OUT, CallStateReason.OUTGOING_STARTED),
    'disconnected': (CallState.TERMINATED, CallStateReason.TERMINATED),
}

# ofono2mm "protocol" setting value <-> ContextProtocol (SetProtocol/Protocol).
CONTEXT_PROTOCOL_TO_SETTING = {
    ContextProtocol.IP: 'ip',
    ContextProtocol.DUAL: 'dual',
}
SETTING_TO_CONTEXT_PROTOCOL = {setting: protocol for protocol, setting in CONTEXT_PROTOCOL_TO_SETTING.items()}
