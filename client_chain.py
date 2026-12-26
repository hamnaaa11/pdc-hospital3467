import Pyro4

reception = Pyro4.Proxy("PYRONAME:example.chainTopology.Reception")
print("Result =", reception.process(["Patient 101 file"]))
