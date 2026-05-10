# US-02: Consultar disponibilidad de especialistas
# Sprint 8 - Salud al Dia | Story Points: 8

def consultar_disponibilidad(especialidad, fecha):
    """Retorna horarios disponibles por especialidad y fecha."""
    return {'especialidad': especialidad, 'fecha': fecha, 'horarios': ['09:00','10:30','14:00']}

def filtrar_por_medico(disponibilidad, medico_id):
    return [h for h in disponibilidad['horarios'] if h]
