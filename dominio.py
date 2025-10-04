from abc import ABC, abstractmethod

# Clase abstracta: Abstracción
class Persona(ABC):
    def __init__(self, codigo: str, nombre: str):
        self.__codigo = codigo
        self.__nombre = nombre

    def get_codigo(self) -> str:
        return self.__codigo

    def get_nombre(self) -> str:
        return self.__nombre

    @abstractmethod
    def mostrar_info(self):
        pass


# Clase concreta: Herencia de Persona
class Estudiante(Persona):
    def __init__(self, codigo: str, nombre: str, nota: float):
        super().__init__(codigo, nombre)
        self.__nota = nota

    def get_nota(self) -> float:
        return self.__nota

    def set_nota(self, nueva_nota: float):
        if 0 <= nueva_nota <= 5:
            self.__nota = nueva_nota
        else:
            print("❌ Nota inválida. Debe estar entre 0 y 5.")

    # Polimorfismo → redefino mostrar_info()
    def mostrar_info(self):
        return f"{self.get_nombre()} ({self.get_codigo()}) - Nota: {self.__nota}"


# Modelo de dominio: un curso con muchos estudiantes
class Curso:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.estudiantes: list[Estudiante] = []

    def adicionar_estudiante(self, codigo: str, nombre: str, nota: float):
        estudiante = Estudiante(codigo, nombre, nota)
        self.estudiantes.append(estudiante)

    def calcular_promedio(self) -> float:
        if len(self.estudiantes) == 0:
            return 0
        return sum(e.get_nota() for e in self.estudiantes) / len(self.estudiantes)

    def listar_estudiantes(self):
        for est in self.estudiantes:
            print(" -", est.mostrar_info())


# Programa principal
def main():
    curso = Curso("POO - Ingeniería de Sistemas")

    try:
        numero_estudiantes = int(input("Digite la cantidad de estudiantes: "))
    except ValueError:
        print("Entrada inválida. Debe ingresar un número entero.")
        return

    for _ in range(numero_estudiantes):
        codigo = input("Digite el código del estudiante: ")
        nombre = input("Digite el nombre del estudiante: ")

        try:
            nota = float(input("Digite la nota del estudiante (0 a 5): "))
        except ValueError:
            print("Entrada inválida. La nota debe ser numérica.")
            continue

        curso.adicionar_estudiante(codigo, nombre, nota)

    print("\n--- Curso registrado ---")
    print(f"Promedio general del curso: {curso.calcular_promedio():.2f}")

    print("\n--- Estudiantes registrados ---")
    curso.listar_estudiantes()


if __name__ == "__main__":
    main()

