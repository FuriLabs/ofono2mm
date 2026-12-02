import asyncio

from dbus_fast.service import ServiceInterface, method, dbus_property
from dbus_fast.constants import PropertyAccess
from dbus_fast import Variant, DBusError

from ofono2mm.logging import ofono2mm_print
from ofono2mm.types import Modem3gppUssdSessionState

class MMModem3gppUssdInterface(ServiceInterface):
    def __init__(self, modem_name, ofono_interfaces, verbose=False):
        super().__init__('org.freedesktop.ModemManager1.Modem.Modem3gpp.Ussd')
        self.modem_name = modem_name
        ofono2mm_print("Initializing 3GPP USSD interface", verbose)
        self.ofono_interfaces = ofono_interfaces
        self.verbose = verbose
        self.props = {
            'State': Variant('u', Modem3gppUssdSessionState.UNKNOWN),
            'NetworkNotification': Variant('s', ''),
            'NetworkRequest': Variant('s', ''),
        }

    def init_ussd(self):
        ofono2mm_print("Initializing signals", self.verbose)

        if 'org.ofono.SupplementaryServices' in self.ofono_interfaces:
            self.ofono_interfaces['org.ofono.SupplementaryServices'].on_notification_received(self.save_notification_received)
            self.ofono_interfaces['org.ofono.SupplementaryServices'].on_request_received(self.save_request_received)
            self.ofono_interfaces['org.ofono.SupplementaryServices'].on_property_changed(self.property_changed)
        else:
            ofono2mm_print("org.ofono.SupplementaryServices was not available when initializing ussd", self.verbose)

    @method()
    async def Initiate(self, command: 's') -> 's':
        ofono2mm_print(f"Initiating USSD with command {command}", self.verbose)

        if 'org.ofono.SupplementaryServices' not in self.ofono_interfaces:
            raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Supplementary services are not available')

        if self.props['State'].value in (Modem3gppUssdSessionState.ACTIVE, Modem3gppUssdSessionState.USER_RESPONSE):
            raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Cannot initiate USSD: a session is already active')

        ret = await self.ofono_interfaces['org.ofono.SupplementaryServices'].call_initiate(command)
        ussd_string = ret[1].value
        ofono2mm_print(f"USSD request result: {ussd_string}", self.verbose)
        return ussd_string

    @method()
    async def Respond(self, response: 's') -> 's':
        ofono2mm_print(f"Respond to 3GPP with command {response}", self.verbose)

        if 'org.ofono.SupplementaryServices' not in self.ofono_interfaces:
            raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Supplementary services are not available')

        if self.props['State'].value in (Modem3gppUssdSessionState.IDLE, Modem3gppUssdSessionState.ACTIVE):
            raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Cannot respond USSD: no active session')

        # when signal strength is low, ofono might take quite some time to respond
        retries = 10
        for attempt in range(retries):
            try:
                result = await self.ofono_interfaces['org.ofono.SupplementaryServices'].call_respond(response)
                return result
            except Exception as e:
                ofono2mm_print(f"Attempt {attempt + 1}: Failed to respond: {e}", self.verbose)
                if str(e) == "Operation already in progress" and attempt < retries - 1:
                    await asyncio.sleep(5)
                else:
                    return ''
        return ''

    @method()
    async def Cancel(self):
        ofono2mm_print("Cancelling USSD request", self.verbose)

        if 'org.ofono.SupplementaryServices' not in self.ofono_interfaces:
            raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Supplementary services are not available')

        try:
            await self.ofono_interfaces['org.ofono.SupplementaryServices'].call_cancel()
        except DBusError as e:
            if "Operation is not active or in progress" in str(e):
                raise DBusError('org.freedesktop.ModemManager1.Error.Core.WrongState', 'Cannot respond USSD: no active session')
        except Exception as e:
            ofono2mm_print(f"Failed to cancel USSD: {e}", self.verbose)

    @dbus_property(access=PropertyAccess.READ)
    def State(self) -> 'u':
        return self.props['State'].value

    def save_notification_received(self, message):
        ofono2mm_print(f"Save notification with message {message}", self.verbose)
        self.props['NetworkNotification'] = Variant('s', message)
        self.emit_properties_changed({'NetworkNotification': self.props['NetworkNotification'].value})

    @dbus_property(access=PropertyAccess.READ)
    def NetworkNotification(self) -> 's':
        return self.props['NetworkNotification'].value

    def save_request_received(self, message):
        ofono2mm_print(f"Save request with message {message}", self.verbose)
        self.props['NetworkRequest'] = Variant('s', message)
        self.emit_properties_changed({'NetworkRequest': self.props['NetworkRequest'].value})

    @dbus_property(access=PropertyAccess.READ)
    def NetworkRequest(self) -> 's':
        return self.props['NetworkRequest'].value

    def property_changed(self, prop, value):
        ofono2mm_print(f"Property changed: {prop}: {value.value}", self.verbose)
        if prop == "State":
            if value.value == 'idle':
                state = Modem3gppUssdSessionState.IDLE
            elif value.value == "active":
                state = Modem3gppUssdSessionState.ACTIVE
            elif value.value == "user-response":
                state = Modem3gppUssdSessionState.USER_RESPONSE
            else:
                state = Modem3gppUssdSessionState.UNKNOWN
            self.props['State'] = Variant('u', state)
            self.emit_properties_changed({'State': self.props['State'].value})
