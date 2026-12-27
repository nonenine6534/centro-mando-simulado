"""Centro de mando simulado: unidades, alertas y tareas de un ejercicio (ficticio)."""
from dataclasses import dataclass, field
PRIORIDADES = {"alta": 0, "media": 1, "baja": 2}

@dataclass
class Tarea:
    titulo: str; responsable: str; prioridad: str = "media"; hecha: bool = False
    def __post_init__(self):
        if self.prioridad not in PRIORIDADES: raise ValueError(f"prioridad inválida: {self.prioridad}")

@dataclass
class CentroMando:
    unidades: list = field(default_factory=list)
    alertas: list = field(default_factory=list)   # (prioridad, texto)
    tareas: list = field(default_factory=list)
    def agregar_unidad(self, nombre, estado="operativa"): self.unidades.append((nombre, estado))
    def alertar(self, texto, prioridad="media"):
        if prioridad not in PRIORIDADES: raise ValueError(f"prioridad inválida: {prioridad}")
        self.alertas.append((prioridad, texto))
    def asignar(self, titulo, responsable, prioridad="media"):
        t = Tarea(titulo, responsable, prioridad); self.tareas.append(t); return t
    def completar(self, titulo):
        for t in self.tareas:
            if t.titulo == titulo and not t.hecha: t.hecha = True; return True
        return False
    def pendientes(self):
        return sorted([t for t in self.tareas if not t.hecha], key=lambda t: PRIORIDADES[t.prioridad])
    def resumen(self):
        operativas = sum(1 for _, e in self.unidades if e == "operativa")
        print(f"Unidades operativas: {operativas}/{len(self.unidades)}")
        for p, texto in sorted(self.alertas, key=lambda a: PRIORIDADES[a[0]]):
            print(f"ALERTA [{p}] {texto}")
        print("Tareas pendientes por prioridad:")
        for t in self.pendientes(): print(f"- [{t.prioridad}] {t.titulo} ({t.responsable})")
        return {"operativas": operativas, "alertas": len(self.alertas), "pendientes": len(self.pendientes())}

if __name__ == "__main__":
    c = CentroMando()
    c.agregar_unidad("Unidad Alfa"); c.agregar_unidad("Unidad Bravo"); c.agregar_unidad("Unidad Charlie", "en mantenimiento")
    c.alertar("Viento fuerte en la zona de ejercicio", "alta"); c.alertar("Revisar radios", "baja")
    c.asignar("Confirmar asistencia", "Alfa", "media"); c.asignar("Suspender práctica al aire libre", "Bravo", "alta")
    c.asignar("Archivar registro", "Charlie", "baja"); c.completar("Confirmar asistencia")
    print(c.resumen())
