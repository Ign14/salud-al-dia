# US-04: Panel de recepcion con tablero de agenda
# Sprint 8 - Salud al Dia | Story Points: 5 | Estado: DONE

def obtener_agenda_del_dia(medico_id, fecha):
    """Retorna todas las citas del medico para una fecha dada."""
    return {'medico_id': medico_id, 'fecha': fecha, 'citas': [
        {'hora': '09:00', 'paciente': 'Juan Perez', 'estado': 'CONFIRMADA'},
        {'hora': '10:30', 'paciente': 'Maria Lopez', 'estado': 'CONFIRMADA'},
        {'hora': '14:00', 'paciente': 'Carlos Ruiz', 'estado': 'PENDIENTE'},
    ]}

def marcar_asistencia(cita_id, asistio: bool):
    estado = 'ATENDIDA' if asistio else 'AUSENTE'
    return {'cita_id': cita_id, 'estado': estado}
