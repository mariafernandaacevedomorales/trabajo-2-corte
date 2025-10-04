class Estudiante:
    def __init__(self, codigo, nombre, nota):
        self.codigo = codigo
        self.nombre = nombre
        self.nota = nota

    def __str__(self):
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Nota: {self.nota}"


class Curso:
    def __init__(self):
        self.estudiantes = []

    def agregar_estudiante(self, estudiante):
        self.estudiantes.append(estudiante)

    def calcular_promedio(self):
        if len(self.estudiantes) == 0:
            return 0
        total = sum([e.nota for e in self.estudiantes])
        return total / len(self.estudiantes)

    def mostrar_estudiantes(self):
        for estudiante in self.estudiantes:
            print(estudiante)


def main():
    curso = Curso()
    cantidad_estudiantes = int(input("Digite la cantidad de estudiantes: "))

    for i in range(cantidad_estudiantes):
        print(f"\nEstudiante {i+1}:")
        codigo = input("Digite el código del estudiante: ")
        nombre = input("Digite el nombre del estudiante: ")
        nota = float(input("Digite la nota del estudiante: "))

        estudiante = Estudiante(codigo, nombre, nota)1
        curso.agregar_estudiante(estudiante)

    print("\n--- Lista de Estudiantes ---")
    curso.mostrar_estudiantes()

    print(f"\nEl promedio general del curso es: {curso.calcular_promedio():.2f}")


if __name__ == "__main__":
    main()
