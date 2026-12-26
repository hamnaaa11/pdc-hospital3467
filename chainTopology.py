import Pyro4


@Pyro4.expose
class Chain:
    """One hospital department that passes a patient file to the next one."""

    def __init__(self, name, next_server):
        self.name = str(name)
        self.next_serverName = str(next_server)
        self.next_server = None

    def process(self, message):
        if self.next_server is None:
            uri = "PYRONAME:example.chainTopology." + self.next_serverName
            self.next_server = Pyro4.Proxy(uri)

        if self.name in message:
            print(f"File is back at {self.name}; the chain is closed!")
            return ["complete at " + self.name]

        print(f"{self.name} forwarding the patient file to {self.next_serverName}")
        message.append(self.name)
        result = self.next_server.process(message)
        result.insert(0, "passed on from " + self.name)
        return result
