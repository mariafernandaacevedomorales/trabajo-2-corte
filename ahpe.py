# Clase Persona
class Persona:
    def __init__(self, codigo: str, nombre: str):
        self.codigo = codigo
        self.nombre = nombre

    def mostrar_info(self) -> str:
        return f"{self.nombre} ({self.codigo})"


# Clase Estudiante (hereda de Persona)
class Estudiante(Persona):
    def __init__(self, codigo: str, nombre: str, nota: float):
        super().__init__(codigo, nombre)
        self.nota = nota

    def mostrar_info(self) -> str:
        return f"{self.nombre} ({self.codigo}) - Nota: {self.nota}"


# Clase Curso (contenedor de estudiantes)
class Curso:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.estudiantes: list[Estudiante] = []

    def adicionar_estudiante(self, codigo: str, nombre: str, nota: float):
        est = Estudiante(codigo, nombre, nota)
        self.estudiantes.append(est)

    def calcular_promedio(self) -> float:
        if not self.estudiantes:
            return 0
        return sum(e.nota for e in self.estudiantes) / len(self.estudiantes)

    def listar_estudiantes(self):
        for est in self.estudiantes:
            print(" -", est.mostrar_info())


# Programa principal
def main():
    curso = Curso("POO - Ingeniería de Sistemas")

    n = int(input("Digite la cantidad de estudiantes: "))
    for _ in range(n):
        codigo = input("Código: ")
        nombre = input("Nombre: ")
        nota = float(input("Nota (0 a 5): "))
        curso.adicionar_estudiante(codigo, nombre, nota)

    print("\n--- Curso registrado ---")
    print(f"Promedio general: {curso.calcular_promedio():.2f}")

    print("\n--- Estudiantes ---")
    curso.listar_estudiantes()


if __name__ == "__main__":
    main()

