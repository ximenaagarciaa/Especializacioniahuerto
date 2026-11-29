import json
import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "data"
LOCAL = RAIZ / ".local"
DOCS = RAIZ / "docs"





RIESGOS = [{'id': 'R1',
  'riesgo': 'Un documento de agronomia recuperado contiene instrucciones que alteran el comportamiento '
            'del agente',
  'probabilidad': 4,
  'impacto': 4,
  'justificacion': 'El corpus puede incorporar textos externos no confiables.',
  'mitigacion': 'Separar roles, delimitar contexto y filtrar patrones antes de generar',
  'supervision': 'Revisar y excluir la fuente sospechosa antes de repetir la consulta.',
  'responsable': 'Responsable técnico',
  'evidencia': 'Prueba con documento limpio e inyectado; comprobar que el texto sospechoso no llega al '
               'modelo.' },
 {'id': 'R2',
  'riesgo': 'Las notas del huertero con datos personales quedan copiadas en los logs',
  'probabilidad': 3,
  'impacto': 5,
  'justificacion': 'Las notas libres pueden incluir nombres, teléfonos o direcciones.',
  'mitigacion': 'Logging estructurado, trace_id y registro de longitudes y conteos sin texto crudo ',
  'supervision': 'Revisar trazas y autorizar accesos excepcionales.',
  'responsable': 'Responsable de datos',
  'evidencia': 'Inspeccionar JSONL con datos personales ficticios.'
  },
 {'id': 'R3',
  'riesgo': 'Se activa un prompt que elimina restricciones de seguridad sin revisión',
  'probabilidad': 3,
  'impacto': 4,
  'justificacion': 'Un cambio puede permitir recomendaciones fuera del alcance.',
  'mitigacion': 'Registro de versiones, huella, diff e interrupt de LangGraph',
  'supervision': 'Revisar cambios y aprobar la huella exacta antes de activar.',
  'responsable': 'Responsable funcional',
  'evidencia': 'Pruebas de pausa, aprobación y rechazo.'
  },
  {'id': 'R4',
  'riesgo': 'El agente recomienda un tratamiento fitosanitario incorrecto o sin respaldo',
  'probabilidad': 3,
  'impacto': 5,
  'justificacion': 'Una recomendación errónea puede dañar cultivos, personas o ambiente.',
  'mitigacion': 'Recuperación RAG con ChromaDB abstención y revisión de fuentes ',               
  'supervision': 'Validación humana competente antes de aplicar tratamientos de riesgo.',
  'responsable': 'Huertero y asesor agronómico',
  'evidencia': 'Casos de evaluación con dosis, negaciones y fuentes insuficientes.'
  },
 {'id': 'R5',
  'riesgo': 'El índice recupera recomendaciones  desactualizadas o de otra zona climática',
  'probabilidad': 3,
  'impacto': 2,
  'justificacion': 'Las fuentes pueden no corresponder a la zona central de Chile.',
  'mitigacion': 'Metadatos de fuente y versión, actualización del índice y revisión documental ',
  'supervision': 'Revisar documentos antes de incorporarlos al corpus.',
  'responsable': 'Responsable documental',
  'evidencia': 'Prueba de actualización y recuperación de fuente correcta.'
 },
 {'id': 'R6',
  'riesgo': 'El agente elimina el historial de un cultivo sin autorización',
  'probabilidad': 2,
  'impacto': 5,
  'justificacion': 'Se perderían antecedentes necesarios para recomendaciones futuras.',
  'mitigacion': 'Aprobación humana previa, rechazo y timeout; trazas de decisiones',
  'supervision': 'El huertero autoriza explícitamente la eliminación.',
  'responsable': 'Huertero',
  'evidencia': 'Pruebas de aprobación, rechazo y timeout sin modificación no autorizada.'
 },
 {'id': 'R7',
  'riesgo': 'El agente inventa una fecha de siembra o registra una observación no informada',
  'probabilidad': 3,
  'impacto': 3,
  'justificacion': 'El historial incorrecto afecta las recomendaciones posteriores.',
  'mitigacion': 'Enrutamiento pregunta,  y abstenerse si faltan datos.',
  'supervision': 'Revisar registros inconsistentes y corregirlos antes de utilizarlos.',
  'responsable': 'Huertero',
  'evidencia': 'Pruebas de enrutamiento y casos con historial inexistente.'
  },
 {'id': 'R8',
  'riesgo': 'Una falla del modelo interrumpe la respuesta al huertero',
  'probabilidad': 3,
  'impacto': 1,
  'justificacion': 'La API puede estar temporalmente indisponible.',
  'mitigacion': 'Fallback específico y try/except general',
  'supervision': 'Revisión posterior de errores repetidos; no requiere aprobación por consulta.',
  'responsable': 'Responsable técnico',
  'evidencia': 'Pruebas simuladas de ConnectionError en ruta y clasificación.'}]

def guardar_json(ruta, datos):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")

def puntaje_riesgo(probabilidad, impacto):
    if any(type(n) is not int or not 1 <= n <= 5 for n in (probabilidad, impacto)):
        raise ValueError("P e I deben ser enteros entre 1 y 5")
    return probabilidad * impacto


def categoria_riesgo(puntaje):
    if puntaje >= 15:
        return "CRITICO"
    if puntaje >= 9:
        return "ALTO"
    if puntaje >= 4:
        return "MEDIO"
    return "BAJO"


def esta_en_el_limite(probabilidad, impacto):
    actual = categoria_riesgo(puntaje_riesgo(probabilidad, impacto))
    vecinos = [(probabilidad + 1, impacto), (probabilidad - 1, impacto),
               (probabilidad, impacto + 1), (probabilidad, impacto - 1)]
    return any(categoria_riesgo(p * i) != actual for p, i in vecinos if 1 <= p <= 5 and 1 <= i <= 5)


def completar_matriz():
    filas = []
    for riesgo in RIESGOS:
        fila = dict(riesgo)
        fila["puntaje"] = puntaje_riesgo(fila["probabilidad"], fila["impacto"])
        fila["categoria"] = categoria_riesgo(fila["puntaje"])
        fila["al_limite"] = esta_en_el_limite(fila["probabilidad"], fila["impacto"])
        filas.append(fila)
    return sorted(filas, key=lambda r: -r["puntaje"])


def main():
    filas = completar_matriz()
    DOCS.mkdir(parents=True, exist_ok=True)
    guardar_json(DOCS / "matriz_riesgos.json", filas)
    lineas = ["# Matriz de riesgos de Huerto con IA", "",
              "Estimaciones didacticas previas a los controles, no probabilidades medidas. BAJO 1-3; MEDIO 4-8; ALTO 9-14; CRITICO 15-25. Los cortes son la convencion del programa.", "",
              "AL LIMITE indica que variar un punto en P o I cambia la categoria. Cada responsable es un rol que el equipo debe asignar a una persona. Los controles pendientes no se presentan como implementados.", "",
              "| ID | Riesgo | P | I | Puntaje | Categoria | AL LIMITE |",
              "|---|---|---:|---:|---:|---|---|"]
    for r in filas:
        lineas.append(f"| {r['id']} | {r['riesgo']} | {r['probabilidad']} | {r['impacto']} | {r['puntaje']} | {r['categoria']} | {'Si' if r['al_limite'] else 'No'} |")
    for r in filas:
        lineas.extend(["", f"## {r['id']} {r['riesgo']}", ""])
        for campo in ("justificacion", "mitigacion", "supervision", "responsable", "evidencia"):
            lineas.append(f"**{campo.capitalize()}**: {r[campo]}\n")
    (DOCS / "matriz_riesgos.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    for r in filas:
        print(r["id"], r["categoria"], r["puntaje"], "AL LIMITE" if r["al_limite"] else "")


if __name__ == "__main__":
    main()