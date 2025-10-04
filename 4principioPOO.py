from abc import ABC, abstractmethod


# Principio de Abstracción
# Clase abstracta Persona define atributos comunes

class Persona(ABC):
    def __init__(self, codigo, nombre):
        self.__codigo = codigo   # Encapsulamiento con atributos privados
        self.__nombre = nombre

    # Métodos de acceso (Encapsulamiento con getters/setters)
    def get_codigo(self):
        return self.__codigo

    def set_codigo(self, codigo):
        self.__codigo = codigo

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    @abstractmethod
    def mostrar_info(self):
        pass


# Principio de Herencia
# Estudiante hereda de Persona

class Estudiante(Persona):
    def __init__(self, codigo, nombre, nota):
        super().__init__(codigo, nombre)  # Herencia de Persona
        self.__nota = nota   # Encapsulamiento

    def get_nota(self):
        return self.__nota

    def set_nota(self, nota):
        self.__nota = nota

    # Principio de Polimorfismo: redefinición del método mostrar_info
    def mostrar_info(self):
        return f"Código: {self.get_codigo()}, Nombre: {self.get_nombre()}, Nota: {self.__nota}"


# Clase Curso (gestiona a los estudiantes)

class Curso:
    def __init__(self):
        self.__estudiantes = []  # Encapsulamiento de la lista

    def agregar_estudiante(self, estudiante: Estudiante):
        self.__estudiantes.append(estudiante)

    def calcular_promedio(self):
        if len(self.__estudiantes) == 0:
            return 0
        total = sum([e.get_nota() for e in self.__estudiantes])
        return total / len(self.__estudiantes)

    def mostrar_estudiantes(self):
        for estudiante in self.__estudiantes:
            # polimorfismo: cada estudiante ejecuta su versión de mostrar_info
            print(estudiante.mostrar_info())



# Función principal

def main():
    curso = Curso()
    cantidad_estudiantes = int(input("Digite la cantidad de estudiantes: "))

    for i in range(cantidad_estudiantes):
        print(f"\nEstudiante {i+1}:")
        codigo = input("Digite el código del estudiante: ")
        nombre = input("Digite el nombre del estudiante: ")
        nota = float(input("Digite la nota del estudiante: "))

        estudiante = Estudiante(codigo, nombre, nota)
        curso.agregar_estudiante(estudiante)

    print("\n--- Lista de Estudiantes ---")
    curso.mostrar_estudiantes()

    print(f"\nEl promedio general del curso es: {curso.calcular_promedio():.2f}")


if __name__ == "__main__":
    main()

