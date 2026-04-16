class Device:
    def __init__(self, did, name):
        self.did = did
        self.name = name
        self.status = False


class SmartHome:
    def __init__(self):
        self.devices = {}

    def add_device(self, device):
        self.devices[device.did] = device

    def toggle(self, did):
        if did in self.devices:
            self.devices[did].status = not self.devices[did].status

    def all_on(self):
        for d in self.devices.values():
            d.status = True

    def all_off(self):
        for d in self.devices.values():
            d.status = False
