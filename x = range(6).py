import random


class Personaje:
    def __init__(self, nombre, vida, ataque, defensa): #atri 
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque
        self.defensa = defensa

#m info
    def mostrar_estado(self):
        print(f"{self.nombre} | Vida: {self.vida} | Ataque: {self.ataque} | Defensa: {self.defensa}")

    def esta_vivo(self):
        return self.vida > 0

    def atacar(self, enemigo):
        # el daño de la variable
        daño = random.randint(self.ataque - 5, self.ataque + 5)

        # la posibilidad de que de un golpe critico
        critico = random.randint(1, 100) <= 20  # 20% de probabilidad

        if critico:
            daño *= 2
            print(f"\n🔥 {self.nombre} hizo un GOLPE CRÍTICO!")

        print(f"\n⚔️ {self.nombre} ataca a {enemigo.nombre}")
        print(f"Daño generado: {daño}")

        enemigo.recibir_daño(daño)
#m 
    def recibir_daño(self, daño):
        daño_final = daño - self.defensa

        if daño_final < 0:
            daño_final = 0

        self.vida -= daño_final

        if self.vida < 0:
            self.vida = 0

        print(f"🛡️ {self.nombre} bloqueó {self.defensa} de daño")
        print(f"💥 {self.nombre} recibió {daño_final} de daño")
        print(f"❤️ Vida restante de {self.nombre}: {self.vida}")

    def curarse(self):
        cura = random.randint(10, 20)
        self.vida += cura
        print(f"\n✨ {self.nombre} se curó {cura} puntos de vida")
        print(f"❤️ Nueva vida: {self.vida}")


# creacion de un personaje
guerrero = Personaje("Guerrero", 120, 25, 8)
mago = Personaje("Mago", 90, 30, 3)

print("=" * 60)
print("🔥 COMIENZA EL COMBATE 🔥")
print("=" * 60)

guerrero.mostrar_estado()
mago.mostrar_estado()

turno = 1

while guerrero.esta_vivo() and mago.esta_vivo():
    print(f"\n{'=' * 20} TURNO {turno} {'=' * 20}")

    # Turno del guerrero
    if guerrero.vida < 40 and random.randint(1, 100) <= 30:
        guerrero.curarse()
    else:
        guerrero.atacar(mago)

    # Si el mago sigue vivo, juega
    if mago.esta_vivo():
        if mago.vida < 30 and random.randint(1, 100) <= 40:
            mago.curarse()
        else:
            mago.atacar(guerrero)

    turno += 1

print("\n" + "=" * 60)
print("🏁 FIN DEL COMBATE")
print("=" * 60)

if guerrero.esta_vivo():
    print(f"🎉 El ganador es {guerrero.nombre}")
else:
    print(f"🎉 El ganador es {mago.nombre}")
    