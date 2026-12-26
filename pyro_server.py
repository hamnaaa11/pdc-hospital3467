import Pyro4


class Server:
    @Pyro4.expose
    def welcomeMessage(self, name):
        return "Welcome to City Hospital, " + str(name)


def startServer():
    server = Server()
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(server)
    ns.register("server", uri)
    print("Hospital reception ready. Object uri =", uri)
    daemon.requestLoop()


if __name__ == "__main__":
    startServer()
