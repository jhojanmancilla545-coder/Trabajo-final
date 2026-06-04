class Personaje:
    def _init_(self, nombre, fuerza, inteligencia, defensa, vida):
        self.nombre = nombre
        self.fuerza = fuerza
        self.inteligencia = inteligencia
        self.defensa = defensa
        self.vida = vida

    def atributos(self):
        print(f"--- {self.nombre} ---")
        print(f"· Fuerza: {self.fuerza}")
        print(f"· Inteligencia: {self.inteligencia}")
        print(f"· Defensa: {self.defensa}")
        print(f"· Vida: {self.vida}")


    def esta_vivo(self):
        return self.vida > 0


    def morir(self):
        self.vida = 0
        print(f"☠️ {self.nombre} ha muerto.") 

    def daño(self, enemigo):
        calculo = self.fuerza - enemigo.defensa
        return max(0, calculo)

    def atacar(self, enemigo):
        daño_realizado = self.daño(enemigo)
        enemigo.vida -= daño_realizado
        print(f"⚔️ {self.nombre} ha realizado {daño_realizado} puntos de daño a {enemigo.nombre}.")
        
        if enemigo.esta_vivo():
            print(f"La vida actual de {enemigo.nombre} es {enemigo.vida}.\n")
        else:
            enemigo.morir()


class Guerrero(Personaje):

    def _init_(self, nombre, fuerza, inteligencia, defensa, vida, espada):
        super()._init_(nombre, fuerza, inteligencia, defensa, vida)
        self.espada = espada

    def atributos(self):
        super().atributos()
        print(f"· Espada: {self.espada}")

    def daño(self, enemigo):
        calculo = (self.fuerza * self.espada) - enemigo.defensa
        return max(0, calculo)


class Mago(Personaje):

    def _init_(self, nombre, fuerza, inteligencia, defensa, vida, libro):
        super()._init_(nombre, fuerza, inteligencia, defensa, vida)
        self.libro = libro

    def atributos(self):
        super().atributos()
        print(f"· Libro: {self.libro}")

    def daño(self, enemigo):
        calculo = (self.inteligencia * self.libro) - enemigo.defensa
        return max(0, calculo)


def combate(jugador_1, jugador_2):
    turno = 1
    print("\n=== ¡QUE COMIENCE EL COMBATE! ===")
    while jugador_1.esta_vivo() and jugador_2.esta_vivo():
        print(f"\n--- TURNO {turno} ---")
        jugador_1.atacar(jugador_2)
        if not jugador_2.esta_vivo():
            break
        jugador_2.atacar(jugador_1)
        turno += 1
        
    print("\n=== FIN DEL COMBATE ===")
    if jugador_1.esta_vivo():
        print(f"🏆 ¡{jugador_1.nombre} ha ganado el combate!")
    elif jugador_2.esta_vivo():
        print(f"🏆 ¡{jugador_2.nombre} ha ganado el combate!")
    else:
        print("🤝 ¡Ha sido un empate!")

if _name_ == "_main_":
    guts = Guerrero("Guts", 20, 10, 10, 100, 5)
    vanessa = Mago("Vanessa", 10, 15, 5, 100, 5)

    guts.atributos()
    vanessa.atributos()

    combate(guts, vanessa)
