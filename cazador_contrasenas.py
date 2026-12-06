
import random
import string



class LongitudInvalida(Exception):
    pass


class DatoNoNumerico(Exception):
    pass


class ContrasenaIncorrecta(Exception):
    pass



class Contraseña:

    def __init__(self, longitud):
        self.longitud = longitud

        self.mayusculas = string.ascii_uppercase
        self.minusculas = string.ascii_lowercase
        self.numeros = string.digits
        self.especiales = "¿¡?=)(/¨*+-%&$#!."

        self.caracteres = (
            self.mayusculas
            + self.minusculas
            + self.numeros
            + self.especiales
        )

    def generar(self):
        
        return "".join(
            random.sample(self.caracteres, self.longitud)
        )

    def validar(self, contrasena):
        
        if len(contrasena) < 8:
            raise ContrasenaIncorrecta(
                "La contraseña debe tener minimo 8 caracteres."
            )

        if len(set(contrasena)) != len(contrasena):
            raise ContrasenaIncorrecta(
                "La contraseña tiene caracteres repetidos."
            )

        if not any(c in self.mayusculas for c in contrasena):
            raise ContrasenaIncorrecta(
                "Falta una letra mayuscula."
            )

        if not any(c in self.minusculas for c in contrasena):
            raise ContrasenaIncorrecta(
                "Falta una letra minuscula."
            )

        if not any(c in self.numeros for c in contrasena):
            raise ContrasenaIncorrecta(
                "Falta un numero."
            )

        if not any(c in self.especiales for c in contrasena):
            raise ContrasenaIncorrecta(
                "Falta un caracter especial."
            )

        return True



class Cofre:

    def __init__(self, nombre, puntos):
        self.nombre = nombre
        self.puntos = puntos

    def abrir(self):
        return (
            f"¡Encontraste un cofre {self.nombre}!"
            f" Ganaste {self.puntos} puntos."
        )



class CofreComun(Cofre):

    def __init__(self):
        super().__init__("Comun", 10)


class CofreRaro(Cofre):

    def __init__(self):
        super().__init__("Raro", 25)


class CofreLegendario(Cofre):

    def __init__(self):
        super().__init__("Legendario", 50)


class CofreMaldito(Cofre):

    def __init__(self):
        super().__init__("Maldito", -20)

    def abrir(self):
        return (
            "¡Cofre maldito! Perdiste 20 puntos."
        )



class JuegoCazador:

    def __init__(self):
        self.puntuacion = 0
        self.ronda = 0

    def solicitar_longitud(self):
        while True:
            try:
                dato = input(
                    "\n¿De cuantos caracteres quieres "
                    "la contraseña? (8 a 79): "
                )

                if not dato.isdigit():
                    raise DatoNoNumerico(
                        "Debes ingresar un numero."
                    )

                longitud = int(dato)

                if longitud < 8 or longitud > 79:
                    raise LongitudInvalida(
                        "La longitud debe estar entre 8 y 79."
                    )

                return longitud

            except DatoNoNumerico as error:
                print("Error:", error)

            except LongitudInvalida as error:
                print("Error:", error)

    def seleccionar_cofre(self):
        cofres = [
            CofreComun(),
            CofreRaro(),
            CofreLegendario()
        ]

        return random.choice(cofres)

    def jugar_ronda(self):
        self.ronda += 1

        print("\n" + "=" * 45)
        print("RONDA", self.ronda)
        print("=" * 45)

        longitud = self.solicitar_longitud()

        generador = Contraseña(longitud)
        contrasena = generador.generar()

        print("\nTu contraseña generada es:")
        print(contrasena)

        print("\nVerificando contraseña...")

        try:
            generador.validar(contrasena)

            print("¡La contraseña es valida!")

            cofre = self.seleccionar_cofre()

            print(cofre.abrir())
            self.puntuacion += cofre.puntos

        except ContrasenaIncorrecta as error:
            print("Contraseña incorrecta:", error)

            cofre = CofreMaldito()

            print(cofre.abrir())
            self.puntuacion += cofre.puntos

        print("\nPuntuacion de esta ronda:", self.puntuacion)

    def iniciar(self):
        print("=" * 45)
        print("       CAZADOR DE CONTRASEÑAS")
        print("=" * 45)

        print("Bienvenido al juego.")
        print("Genera contraseñas y descubre los cofres.")
        print("\nReglas:")
        print("- Minimo 8 caracteres.")
        print("- Una mayuscula como minimo.")
        print("- Una minuscula como minimo.")
        print("- Un numero como minimo.")
        print("- Un caracter especial como minimo.")
        print("- No se permiten caracteres repetidos.")

        continuar = "s"

        while continuar.lower() == "s":

            self.jugar_ronda()

            print("\nPuntuacion acumulada:", self.puntuacion)

            continuar = input(
                "\n¿Deseas jugar otra ronda? (s/n): "
            )

            while continuar.lower() not in ["s", "n"]:
                continuar = input(
                    "Escribe solamente s o n: "
                )

        print("\n" + "=" * 45)
        print("          FIN DEL JUEGO")
        print("=" * 45)
        print("Rondas jugadas:", self.ronda)
        print("Puntuacion final:", self.puntuacion)
        print("¡Gracias por jugar!")



if __name__ == "__main__":

    juego = JuegoCazador()
    juego.iniciar()
