# US-01: Reservar cita medica
# Sprint 8 - Salud al Dia
# Story Points: 13

def reservar_cita(paciente_id, medico_id, fecha, hora):
    """
    Permite al paciente reservar una cita medica online.
    Criterios de aceptacion:
    - Seleccionar especialidad, medico y horario disponible
    - Confirmacion via email/notificacion push
    - Cancelacion/reagendamiento con 24h de anticipacion
    """
    cita = {
        'paciente_id': paciente_id,
        'medico_id': medico_id,
        'fecha': fecha,
        'hora': hora,
        'estado': 'CONFIRMADA'
    }
    return cita

def cancelar_cita(cita_id, horas_anticipacion):
    if horas_anticipacion >= 24:
        return {'estado': 'CANCELADA', 'cita_id': cita_id}
    raise ValueError('Cancelacion con menos de 24h no permitida')
