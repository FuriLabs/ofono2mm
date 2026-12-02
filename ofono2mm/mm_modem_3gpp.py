import asyncio

from copy import deepcopy

from dbus_fast.service import ServiceInterface, method, dbus_property
from dbus_fast.constants import PropertyAccess
from dbus_fast import Variant, DBusError

from ofono2mm.logging import ofono2mm_print
from ofono2mm.types import BearerAllowedAuth, BearerIpFamily, Modem3gppFacility, Modem3gppNetworkAvailability, Modem3gppPacketServiceState, Modem3gppRegistrationState, ModemAccessTechnology

class MMModem3gppInterface(ServiceInterface):
    def __init__(self, ofono_client, modem_name, ofono_interfaces, ofono_interface_props, verbose=False):
        super().__init__('org.freedesktop.ModemManager1.Modem.Modem3gpp')
        self.modem_name = modem_name
        ofono2mm_print("Initializing 3GPP interface", verbose)
        self.ofono_client = ofono_client
        self.ofono_interfaces = ofono_interfaces
        self.ofono_interface_props = ofono_interface_props
        self.verbose = verbose
        self.props = {
            'Imei': Variant('s', ''),
            'RegistrationState': Variant('u', Modem3gppRegistrationState.IDLE),
            'NetworkRejection': Variant('a{sv}', {
                'error': Variant('u', 0) # hardcoded value none MM_NETWORK_ERROR_NONE
            }),
            'OperatorCode': Variant('s', ''),
            'OperatorName': Variant('s', ''),
            'EnabledFacilityLocks': Variant('u', Modem3gppFacility.NONE),
            'SubscriptionState': Variant('u', 0), # on runtime unknown MM_MODEM_3GPP_SUBSCRIPTION_STATE_UNKNOWN
            'EpsUeModeOperation': Variant('u', 4), # on runtime CSPS2 MM_MODEM_3GPP_EPS_UE_MODE_OPERATION_CSPS_2
            'Pco': Variant('a(ubay)', []),
            'InitialEpsBearer': Variant('o', '/org/freedesktop/ModemManager1/Bearer/0'),
            'InitialEpsBearerSettings': Variant('a{sv}', {
                'profile-id': Variant('i', 1),
                'profile-name': Variant('s', ''),
                'apn': Variant('s', ''),
                'allowed-auth': Variant('u', BearerAllowedAuth.NONE),
                'ip-type': Variant('u', BearerIpFamily.IPV4V6)
            }),
            'PacketServiceState': Variant('u', Modem3gppPacketServiceState.UNKNOWN),
            'Nr5gRegistrationSettings': Variant('a{sv}', {
                'mico-mode': Variant('u', 0), # hardcoded value unknown MM_MODEM_3GPP_MICO_MODE_UNKNOWN
                'drx-cycle': Variant('u', 0) # hardcoded value unknown MM_MODEM_3GPP_DRX_CYCLE_UNKNOWN
            })
        }

    async def set_props(self):
        ofono2mm_print("Setting properties", self.verbose)

        old_props = deepcopy(self.props)

        if 'org.ofono.SimManager' in self.ofono_interface_props and 'Present' in self.ofono_interface_props['org.ofono.SimManager'].props:
            if not self.ofono_interface_props['org.ofono.SimManager']['Present'].value:
                ofono2mm_print("SIM is not present. no need to set 3gpp props", self.verbose)
                return
        else:
            ofono2mm_print("SIM manager is not up yet. cannot set 3gpp props", self.verbose)
            return

        sim_props = self.ofono_interface_props['org.ofono.SimManager']
        pin_required = sim_props['PinRequired'].value if 'PinRequired' in sim_props.props else None

        if 'LockedPins' in sim_props.props and 'pin' in sim_props['LockedPins'].value:
            self.props['EnabledFacilityLocks'] = Variant('u', Modem3gppFacility.SIM)
        else:
            self.props['EnabledFacilityLocks'] = Variant('u', Modem3gppFacility.NONE)

        if pin_required is not None and pin_required != 'none':
            return

        if 'org.ofono.NetworkRegistration' in self.ofono_interface_props:
            self.props['OperatorName'] = Variant('s', self.ofono_interface_props['org.ofono.NetworkRegistration']['Name'].value if "Name" in self.ofono_interface_props['org.ofono.NetworkRegistration'].props else '')

            MCC = ''
            if 'MobileCountryCode' in self.ofono_interface_props['org.ofono.NetworkRegistration'].props:
                MCC = self.ofono_interface_props['org.ofono.NetworkRegistration']['MobileCountryCode'].value

            MNC = ''
            if 'MobileNetworkCode' in self.ofono_interface_props['org.ofono.NetworkRegistration'].props:
                MNC = self.ofono_interface_props['org.ofono.NetworkRegistration']['MobileNetworkCode'].value

            self.props['OperatorCode'] = Variant('s', f'{MCC}{MNC}')
            if 'Status' in self.ofono_interface_props['org.ofono.NetworkRegistration'].props:
                if self.ofono_interface_props['org.ofono.NetworkRegistration']['Status'].value == "unregistered":
                    self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.IDLE)
                    self.props['PacketServiceState'] = Variant('u', Modem3gppPacketServiceState.DETACHED)
                elif self.ofono_interface_props['org.ofono.NetworkRegistration']['Status'].value == "registered":
                    self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.HOME)
                    self.props['PacketServiceState'] = Variant('u', Modem3gppPacketServiceState.ATTACHED)
                elif self.ofono_interface_props['org.ofono.NetworkRegistration']['Status'].value == "searching":
                    self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.SEARCHING)
                    self.props['PacketServiceState'] = Variant('u', Modem3gppPacketServiceState.UNKNOWN)
                elif self.ofono_interface_props['org.ofono.NetworkRegistration']['Status'].value == "denied":
                    self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.DENIED)
                    self.props['PacketServiceState'] = Variant('u', Modem3gppPacketServiceState.UNKNOWN)
                elif self.ofono_interface_props['org.ofono.NetworkRegistration']['Status'].value == "unknown":
                    self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.UNKNOWN)
                    self.props['PacketServiceState'] = Variant('u', Modem3gppPacketServiceState.UNKNOWN)
                elif self.ofono_interface_props['org.ofono.NetworkRegistration']['Status'].value == "roaming":
                    self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.ROAMING)
                    self.props['PacketServiceState'] = Variant('u', Modem3gppPacketServiceState.ATTACHED)
            else:
                self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.UNKNOWN)
        else:
            self.props['OperatorName'] = Variant('s', '')
            self.props['OperatorCode'] = Variant('s', '')
            self.props['RegistrationState'] = Variant('u', Modem3gppRegistrationState.UNKNOWN)

        if 'org.ofono.Modem' in self.ofono_interface_props:
            self.props['Imei'] = Variant('s', self.ofono_interface_props['org.ofono.Modem']['Serial'].value if 'Serial' in self.ofono_interface_props['org.ofono.Modem'].props else '')
        else:
            self.props['Imei'] = Variant('s', '')

        if 'org.ofono.ConnectionManager' in self.ofono_interfaces:
            try:
                contexts = await self.ofono_interfaces['org.ofono.ConnectionManager'].call_get_contexts()
                for ctx in contexts:
                    ctx_type = ctx[1].get('Type', Variant('s', '')).value
                    if ctx_type.lower() == "internet":
                        apn = ctx[1].get('AccessPointName', Variant('s', '')).value
                        auth_method = ctx[1].get('AuthenticationMethod', Variant('s', '')).value

                        self.props['InitialEpsBearerSettings'].value['apn'] = Variant('s', f'{apn}')
                        if auth_method == 'none':
                            self.props['InitialEpsBearerSettings'].value['allowed-auth'] = Variant('u', BearerAllowedAuth.NONE)
                        elif auth_method == 'pap':
                            self.props['InitialEpsBearerSettings'].value['allowed-auth'] = Variant('u', BearerAllowedAuth.PAP)
                        elif auth_method == 'chap':
                            self.props['InitialEpsBearerSettings'].value['allowed-auth'] = Variant('u', BearerAllowedAuth.CHAP)
                        else:
                            self.props['InitialEpsBearerSettings'].value['allowed-auth'] = Variant('u', BearerAllowedAuth.UNKNOWN)
            except Exception as e:
                ofono2mm_print(f"Failed to set eps bearer settings: {e}", self.verbose)

        changed_props = {}
        for prop in self.props:
            if self.props[prop].value != old_props[prop].value:
                changed_props.update({ prop: self.props[prop].value })

        if changed_props:
            self.emit_properties_changed(changed_props)

    @method()
    async def Register(self, operator_id: 's'):
        ofono2mm_print(f"Register with operator id '{operator_id}'", self.verbose)

        if 'org.ofono.NetworkRegistration' in self.ofono_interface_props and 'Status' in self.ofono_interface_props['org.ofono.NetworkRegistration'].props:
            if self.ofono_interface_props['org.ofono.NetworkRegistration']['Status'].value == "unknown":
                raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Device not yet enabled')
        else:
            raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Device not yet enabled')

        if operator_id == "":
            if 'org.ofono.NetworkRegistration' in self.ofono_interfaces:
                try:
                    await self.ofono_interfaces['org.ofono.NetworkRegistration'].call_register()
                except DBusError:
                    ofono2mm_print("Failed to register to default operator", self.verbose)
            return
        try:
            ofono_operator_interface = self.ofono_client["ofono_operator"][f"{self.modem_name}/operator/{operator_id}"]['org.ofono.NetworkOperator']
            await ofono_operator_interface.call_register()
        except DBusError:
            ofono2mm_print(f"Failed to register to operator_id {operator_id}", self.verbose)

    @method()
    async def Scan(self) -> 'aa{sv}':
        ofono2mm_print("Scanning the network", self.verbose)

        operators = []
        if 'org.ofono.NetworkRegistration' not in self.ofono_interfaces:
            return operators

        ofono_operators = await self.ofono_interfaces['org.ofono.NetworkRegistration'].call_scan()
        for ofono_operator in ofono_operators:
            mm_operator = {}
            status = ofono_operator[1].get('Status', Variant('s', 'unknown')).value

            if status == "unknown":
                mm_operator.update({'status': Variant('u', Modem3gppNetworkAvailability.UNKNOWN)})
            if status == "available":
                mm_operator.update({'status': Variant('u', Modem3gppNetworkAvailability.AVAILABLE)})
            if status == "current":
                mm_operator.update({'status': Variant('u', Modem3gppNetworkAvailability.CURRENT)})
            if status == "forbidden":
                mm_operator.update({'status': Variant('u', Modem3gppNetworkAvailability.FORBIDDEN)})

            name = ofono_operator[1].get('Name', Variant('s', '')).value
            mcc = ofono_operator[1].get('MobileCountryCode', Variant('s', '')).value
            mnc = ofono_operator[1].get('MobileNetworkCode', Variant('s', '')).value

            mm_operator['operator-long'] = Variant('s', name)
            mm_operator['operator-short'] = Variant('s', name)
            mm_operator['operator-code'] = Variant('s', f"{mcc}{mnc}")

            current_tech = ModemAccessTechnology.UNKNOWN
            technologies = ofono_operator[1].get('Technologies', Variant('as', [])).value
            for tech in technologies:
                if tech == "nr":
                    current_tech |= ModemAccessTechnology.NR5G
                elif tech == "lte":
                    current_tech |= ModemAccessTechnology.LTE
                elif tech == "umts":
                    current_tech |= ModemAccessTechnology.UMTS
                elif tech == "gsm":
                    current_tech |= ModemAccessTechnology.GSM

            mm_operator.update({'access-technology': Variant('u', current_tech)})
            operators.append(mm_operator)

        return operators

    @method()
    def SetEpsUeModeOperation(self, mode: 'u'):
        raise DBusError('org.freedesktop.ModemManager1.Error.Core.Unsupported', 'Cannot set UE mode of operation for EPS: operation not supported')

    @method()
    def SetInitialEpsBearerSettings(self, settings: 'a{sv}'):
        raise DBusError('org.freedesktop.ModemManager1.Error.Core.Unsupported', 'Operation not supported')

    @method()
    def SetNr5gRegistrationSettings(self, properties: 'a{sv}'):
        raise DBusError('org.freedesktop.ModemManager1.Error.Core.Unsupported', 'Operation not supported')

    @method()
    def DisableFacilityLock(self, properties: '(us)'):
        raise DBusError('org.freedesktop.ModemManager1.Error.Core.Unsupported', 'Operation not supported')

    @method()
    def SetCarrierLock(self, data: 'ay'):
        raise DBusError('org.freedesktop.ModemManager1.Error.Core.Unsupported', 'Cannot send set carrier lock request to modem: operation not supported')

    @method()
    def SetPacketServiceState(self, state: 'u'):
        raise DBusError('org.freedesktop.ModemManager1.Error.Core.Unsupported', 'Explicit packet service attach/detach operation not supported')

    @dbus_property(access=PropertyAccess.READ)
    def Imei(self) -> 's':
        return self.props['Imei'].value

    @dbus_property(access=PropertyAccess.READ)
    def RegistrationState(self) -> 'u':
        return self.props['RegistrationState'].value

    @dbus_property(access=PropertyAccess.READ)
    def NetworkRejection(self) -> 'a{sv}':
        return self.props['NetworkRejection'].value

    @dbus_property(access=PropertyAccess.READ)
    def OperatorCode(self) -> 's':
        return self.props['OperatorCode'].value

    @dbus_property(access=PropertyAccess.READ)
    def OperatorName(self) -> 's':
        return self.props['OperatorName'].value

    @dbus_property(access=PropertyAccess.READ)
    def EnabledFacilityLocks(self) -> 'u':
        return self.props['EnabledFacilityLocks'].value

    @dbus_property(access=PropertyAccess.READ)
    def SubscriptionState(self) -> 'u':
        return self.props['SubscriptionState'].value

    @dbus_property(access=PropertyAccess.READ)
    def EpsUeModeOperation(self) -> 'u':
        return self.props['EpsUeModeOperation'].value

    @dbus_property(access=PropertyAccess.READ)
    def Pco(self) -> 'a(ubay)':
        return self.props['Pco'].value

    @dbus_property(access=PropertyAccess.READ)
    def InitialEpsBearer(self) -> 'o':
        return self.props['InitialEpsBearer'].value

    @dbus_property(access=PropertyAccess.READ)
    def InitialEpsBearerSettings(self) -> 'a{sv}':
        return self.props['InitialEpsBearerSettings'].value

    @dbus_property(access=PropertyAccess.READ)
    def PacketServiceState(self) -> 'u':
        return self.props['PacketServiceState'].value

    @dbus_property(access=PropertyAccess.READ)
    def Nr5gRegistrationSettings(self) -> 'a{sv}':
        return self.props['Nr5gRegistrationSettings'].value

    def ofono_changed(self, _name, _varval):
        asyncio.create_task(self.set_props())

    def ofono_interface_changed(self, _iface):
        def ch(_name, _varval):
            asyncio.create_task(self.set_props())
        return ch
