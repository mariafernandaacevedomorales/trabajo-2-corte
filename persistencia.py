from abc import ABC, abstractmethod
import json


# --- Clase abstracta (Abstracción) ---
class Estudiante(ABC):
    def __init__(self, codigo: str, nombre: str):
        self._codigo = codigo
        self._nombre = nombre

    @property
    def codigo(self):
        return self._codigo

    @property
    def nombre(self):
        return self._nombre

    @abstractmethod
    def calcular_promedio(self) -> float:
        pass

    @abstractmethod
    def to_dict(self) -> dict:
        pass

    @staticmethod
    @abstractmethod
    def from_dict(data: dict):
        pass

    def __str__(self):
        return f"{self._nombre} (Código: {self._codigo})"


# --- Subclases (Herencia + Polimorfismo) ---
class EstudianteNotas(Estudiante):
    def __init__(self, codigo: str, nombre: str, notas: list[float]):
        super().__init__(codigo, nombre)
        self._notas = notas

    def calcular_promedio(self) -> float:
        return sum(self._notas) / len(self._notas) if self._notas else 0

    def to_dict(self) -> dict:
        return {"tipo": "notas", "codigo": self._codigo, "nombre": self._nombre, "notas": self._notas}

    @staticmethod
    def from_dict(data: dict):
        return EstudianteNotas(data["codigo"], data["nombre"], data["notas"])


class EstudianteBecado(Estudiante):
    def __init__(self, codigo: str, nombre: str, notas: list[float], bono: float):
        super().__init__(codigo, nombre)
        self._notas = notas
        self._bono = bono

    def calcular_promedio(self) -> float:
        promedio = sum(self._notas) / len(self._notas) if self._notas else 0
        return promedio + self._bono

    def to_dict(self) -> dict:
        return {"tipo": "becado", "codigo": self._codigo, "nombre": self._nombre, "notas": self._notas, "bono": self._bono}

    @staticmethod
    def from_dict(data: dict):
        return EstudianteBecado(data["codigo"], data["nombre"], data["notas"], data["bono"])


class EstudianteRecuperacion(Estudiante):
    def __init__(self, codigo: str, nombre: str, notas: list[float], nota_recuperacion: float):
        super().__init__(codigo, nombre)
        self._notas = notas
        self._nota_recuperacion = nota_recuperacion

    def calcular_promedio(self) -> float:
        promedio = sum(self._notas) / len(self._notas) if self._notas else 0
        return max(promedio, self._nota_recuperacion)

    def to_dict(self) -> dict:
        return {"tipo": "recuperacion", "codigo": self._codigo, "nombre": self._nombre, "notas": self._notas, "nota_recuperacion": self._nota_recuperacion}

    @staticmethod
    def from_dict(data: dict):
        return EstudianteRecuperacion(data["codigo"], data["nombre"], data["notas"], data["nota_recuperacion"])


# --- Clase Curso con persistencia ---
class Curso:
    def __init__(self, nombre: str):
        self._nombre = nombre
        self._estudiantes: list[Estudiante] = []

    def agregar_estudiante(self, estudiante: Estudiante):
        self._estudiantes.append(estudiante)

    def calcular_promedio_curso(self) -> float:
        if not self._estudiantes:
            return 0
        return sum(est.calcular_promedio() for est in self._estudiantes) / len(self._estudiantes)

    def listar_estudiantes(self):
        for est in self._estudiantes:
            print(f"- {est}: Promedio = {est.calcular_promedio():.2f}")

    # Persistencia en JSON
    def guardar_en_archivo(self, archivo: str):
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump([est.to_dict() for est in self._estudiantes], f, indent=4)

    def cargar_desde_archivo(self, archivo: str):
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
                for d in datos:
                    if d["tipo"] == "notas":
                        self._estudiantes.append(EstudianteNotas.from_dict(d))
                    elif d["tipo"] == "becado":
                        self._estudiantes.append(EstudianteBecado.from_dict(d))
                    elif d["tipo"] == "recuperacion":
                        self._estudiantes.append(EstudianteRecuperacion.from_dict(d))
        except FileNotFoundError:
            print("⚠️ No se encontró el archivo, se inicia con curso vacío.")


# --- Programa principal ---
def main():
    curso = Curso("Matemáticas")

    # Cargar datos previos si existen
    curso.cargar_desde_archivo("estudiantes.json")

    print("\n=== Registro de Estudiantes ===")
    curso.agregar_estudiante(EstudianteNotas("S001", "Laura", [3.5, 4.0, 4.2]))
    curso.agregar_estudiante(EstudianteBecado("S002", "Carlos", [4.0, 4.2, 4.5], 0.5))
    curso.agregar_estudiante(EstudianteRecuperacion("S003", "Ana", [2.5, 3.0, 2.8], 3.5))

    curso.listar_estudiantes()
    print(f"\nPromedio del curso: {curso.calcular_promedio_curso():.2f}")

    # Guardar datos actualizados
    curso.guardar_en_archivo("estudiantes.json")


if __name__ == "__main__":
    main()
