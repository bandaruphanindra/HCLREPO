class Networkerror(RuntimeError):
    def init(self, arg):
        self.args = arg

try:
    raise Networkerror("Bad hostname")
except Networkerror as e:
    # print(e.args)
    print(e)
