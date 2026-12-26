import Pyro4
import chainTopology

current_server = "Pharmacy"
next_server = "Reception"
servername = "example.chainTopology." + current_server

daemon = Pyro4.Daemon()
obj = chainTopology.Chain(current_server, next_server)
uri = daemon.register(obj)
ns = Pyro4.locateNS()
ns.register(servername, uri)

print(current_server + " server started")
daemon.requestLoop()
