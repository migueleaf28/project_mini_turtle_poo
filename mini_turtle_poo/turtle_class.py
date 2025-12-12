class Tortuga:
    def __init__(self):
        self.posicion_x = 0
        self.posicion_y = 0

    def reiniciar(self):
        self.posicion_x = 0
        self.posicion_y = 0
        return self

    def adelante(self, pasos):
        print(" " * self.posicion_x + "-" * pasos + ">")
        self.posicion_x += pasos
        return self

    def abajo(self, pasos):
        for _ in range(pasos):
            print(" " * self.posicion_x + "|")
        print(" " * self.posicion_x + "V")
        self.posicion_y += pasos
        return self