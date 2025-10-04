from abc import ABC, abstractmethod
import json
from statistics import mean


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
        """Convierte el estudiante en un diccionario para persistencia"""
        pass

    @staticmethod
    @abstractmethod
    def from_dict(data: dict):
        """Crea un estudiante a partir de un diccionario"""
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(codigo={self._codigo}, nombre={self._nombre})"


# --- Subclases (Herencia + Polimorfismo) ---
class EstudianteNotas(Estudiante):
    def __init__(self, codigo: str, nombre: str, notas: list[float]):
        super().__init__(codigo, nombre)
        self.notas = notas

    def calcular_promedio(self) -> float:
        return mean(self.notas) if self.notas else 0.0

    def to_dict(self) -> dict:
        return {
            "tipo": "notas",
            "codigo": self.codigo,
            "nombre": self.nombre,
            "notas": self.notas
        }

    @staticmethod
    def from_dict(data: dict):
        return EstudianteNotas(data["codigo"], data["nombre"], data["notas"])


class EstudianteInvestigacion(Estudiante):
    def __init__(self, codigo: str, nombre: str, calificacion_proyecto: float, calificacion_informe: float):
        super().__init__(codigo, nombre)
        self.calificacion_proyecto = calificacion_proyecto
        self.calificacion_informe = calificacion_informe

    def calcular_promedio(self) -> float:
        return (self.calificacion_proyecto * 0.6) + (self.calificacion_informe * 0.4)

    def to_dict(self) -> dict:
        return {
            "tipo": "investigacion",
            "codigo": self.codigo,
            "nombre": self.nombre,
            "calificacion_proyecto": self.calificacion_proyecto,
            "calificacion_informe": self.calificacion_informe
        }

    @staticmethod
    def from_dict(data: dict):
        return EstudianteInvestigacion(
            data["codigo"], data["nombre"],
            data["calificacion_proyecto"], data["calificacion_informe"]
        )


# --- Clase de gestión con persistencia ---
class Universidad:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.estudiantes: list[Estudiante] = []

    def adicionar_estudiante(self, estudiante: Estudiante):
        self.estudiantes.append(estudiante)

    def calcular_promedio_general(self) -> float:
        if not self.estudiantes:
            return 0.0
        return mean([e.calcular_promedio() for e in self.estudiantes])

    def guardar_estudiantes(self, archivo="estudiantes.json"):
        data = [e.to_dict() for e in self.estudiantes]
        with open(archivo, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def cargar_estudiantes(self, archivo="estudiantes.json"):
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                data = json.load(f)
                for e in data:
                    if e["tipo"] == "notas":
                        self.adicionar_estudiante(EstudianteNotas.from_dict(e))
                    elif e["tipo"] == "investigacion":
                        self.adicionar_estudiante(EstudianteInvestigacion.from_dict(e))
        except FileNotFoundError:
            print("⚠️ No se encontró el archivo de estudiantes, iniciando vacío.")


# --- Programa principal ---
def main():
    uni = Universidad("Universidad POO")
    uni.cargar_estudiantes()

    while True:
        print("\n--- Menú Universidad ---")
        print("1. Agregar estudiante con notas")
        print("2. Agregar estudiante de investigación")
        print("3. Calcular promedio general")
        print("4. Guardar y salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            notas = [float(x) for x in input("Ingrese notas separadas por coma: ").split(",")]
            uni.adicionar_estudiante(EstudianteNotas(codigo, nombre, notas))

        elif opcion == "2":
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            cal_proyecto = float(input("Calificación proyecto: "))
            cal_informe = float(input("Calificación informe: "))
            uni.adicionar_estudiante(EstudianteInvestigacion(codigo, nombre, cal_proyecto, cal_informe))

        elif opcion == "3":
            print(f"📊 Promedio general: {uni.calcular_promedio_general():.2f}")

        elif opcion == "4":
            uni.guardar_estudiantes()
            print("✅ Estudiantes guardados. Saliendo...")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
