# 🏥 PlataformaSalud v1.0 — Centro Médico "Salud al Día"

> **GRY2201 Gestión de Requisitos — Duoc UC**
> > Alumno: Ignacio Miño Astorga | Semana 9 — EFT
> >
> > ![Estado](https://img.shields.io/badge/Estado-En%20Desarrollo-blue)
> > ![Sprint](https://img.shields.io/badge/Sprint-8%20de%207-orange)
> > ![Story Points](https://img.shields.io/badge/Story%20Points-153-green)
> > ![Metodología](https://img.shields.io/badge/Metodología-Scrum-purple)
> >
> > ---
> >
> > ## 📋 Descripción del Proyecto
> >
> > Sistema integral de gestión médica para el **Centro Médico "Salud al Día"**, desarrollado con metodología Scrum. Permite a pacientes agendar citas en línea, recibir recordatorios por SMS, consultar historial clínico y gestionar prescripciones médicas.
> >
> > ---
> >
> > ## 🛠️ Stack Tecnológico
> >
> > | Capa | Tecnología |
> > |------|-----------|
> > | Frontend | React.js 18 + TypeScript |
> > | Backend | Node.js 20 + Express |
> > | Base de Datos | PostgreSQL 15 |
> > | Autenticación | JWT + bcrypt |
> > | SMS | Twilio API |
> > | Cloud | AWS EC2 / RDS / S3 |
> > | DevOps | Docker + GitHub Actions |
> > | Control de Versiones | Git + GitHub |
> >
> > ---
> >
> > ## 📖 Historias de Usuario — Product Backlog (153 SP)
> >
> > | ID | Historia de Usuario | SP | Sprint | Estado |
> > |----|--------------------|----|--------|--------|
> > | HU01 | Registro de Paciente con RUT | 5 | Sprint 1 | ✅ Done |
> > | HU02 | Agendamiento Online 24/7 | 13 | Sprint 2 | ✅ Done |
> > | HU03 | Recordatorio Automático SMS | 8 | Sprint 3 | ✅ Done |
> > | HU04 | Panel de Recepción con Agenda | 8 | Sprint 4 | ✅ Done |
> > | HU05 | Historial Clínico del Paciente | 13 | Sprint 4 | 🔄 In Progress |
> > | HU06 | Gestión de Prescripciones Médicas | 8 | Sprint 4 | 🔄 In Progress |
> > | HU07 | Notificaciones y Alertas del Sistema | 5 | Sprint 5 | 📋 Backlog |
> > | HU08 | Reportes y Estadísticas Médicas | 13 | Sprint 5 | 📋 Backlog |
> > | HU09 | Módulo de Telemedicina y Videoconsulta | 21 | Sprint 5 | 📋 Backlog |
> > | HU10 | Gestión de Pagos y Facturación | 13 | Sprint 6 | 📋 Backlog |
> > | HU11 | Administración de Usuarios y Roles | 8 | Sprint 6 | 📋 Backlog |
> > | HU12 | Integración con Laboratorios Externos | 13 | Sprint 6 | 📋 Backlog |
> > | HU13 | Portal de Información al Paciente | 5 | Sprint 7 | 📋 Backlog |
> > | HU14 | Auditoría y Trazabilidad del Sistema | 8 | Sprint 7 | 📋 Backlog |
> > | HU15 | Respaldo, Recuperación y Alta Disponibilidad | 21 | Sprint 7 | 📋 Backlog |
> >
> > **Total: 153 Story Points** | Escala Fibonacci: 5, 8, 13, 21
> >
> > ---
> >
> > ## 🗓️ Planificación de Sprints
> >
> > | Sprint | Período | HUs | SP | Objetivo |
> > |--------|---------|-----|----|----------|
> > | Sprint 1 | 01/06 – 14/06/2026 | HU01 | 5 | Registro y autenticación de pacientes |
> > | Sprint 2 | 15/06 – 28/06/2026 | HU02 | 13 | Módulo de agendamiento online |
> > | Sprint 3 | 29/06 – 12/07/2026 | HU03 | 8 | Recordatorios SMS automatizados |
> > | Sprint 4 | 13/07 – 26/07/2026 | HU04, HU05, HU06 | 29 | Panel recepción e historial clínico |
> > | Sprint 5 | 27/07 – 09/08/2026 | HU07, HU08, HU09 | 39 | Notificaciones, reportes y telemedicina |
> > | Sprint 6 | 10/08 – 23/08/2026 | HU10, HU11, HU12 | 34 | Pagos, roles e integración labs |
> > | Sprint 7 | 24/08 – 04/09/2026 | HU13, HU14, HU15 | 34 | Portal, auditoría y alta disponibilidad |
> >
> > ---
> >
> > ## ⚙️ Requisitos Funcionales
> >
> > | ID | Módulo | Descripción |
> > |----|--------|-------------|
> > | RF01 | Registro Paciente | Registro con RUT, validación y SMS confirmación (≤ 60s) |
> > | RF02 | Agendamiento | Agendamiento online con disponibilidad en tiempo real |
> > | RF03 | Gestión Médicos | Administración de horarios y especialidades |
> > | RF04 | Recordatorios | SMS automático 24h antes con confirmación bidireccional |
> > | RF05 | Historial Clínico | Acceso completo al historial del paciente |
> > | RF06 | Prescripciones | Emisión y seguimiento de recetas médicas |
> > | RF07 | Reportes | Estadísticas de atención y métricas de operación |
> > | RF08 | Telemedicina | Videoconsultas con grabación y ficha electrónica |
> > | RF09 | Pagos | Facturación electrónica y FONASA/ISAPRE |
> > | RF10 | Administración | Gestión de usuarios, roles y permisos |
> >
> > ---
> >
> > ## 🔒 Requisitos No Funcionales
> >
> > | ID | Categoría | Especificación |
> > |----|-----------|---------------|
> > | RNF01 | Rendimiento | Tiempo de respuesta ≤ 3 segundos (p95) |
> > | RNF02 | Disponibilidad | Uptime 99.9% — 24/7/365 |
> > | RNF03 | Seguridad | OWASP Top 10, HTTPS, JWT + refresh tokens |
> > | RNF04 | Escalabilidad | 500 usuarios concurrentes sin degradación |
> > | RNF05 | Privacidad | Cumplimiento RGPD + Ley 19.628 (Chile) |
> > | RNF06 | Usabilidad | Flujo de agendamiento en máximo 4 pasos |
> > | RNF07 | Mantenibilidad | Cobertura de tests ≥ 80% |
> > | RNF08 | Portabilidad | Compatible Android 10+, iOS 14+, Chrome/Firefox/Edge |
> >
> > ---
> >
> > ## 🌿 Estructura de Ramas
> >
> > ```
> > main
> > ├── develop
> > │   ├── feature/HU01-registro-paciente
> > │   ├── feature/HU02-agendamiento-online
> > │   ├── feature/HU03-recordatorio-sms
> > │   ├── feature/HU04-panel-recepcion
> > │   └── feature/HU05-historial-clinico
> > ├── sprint/sprint-1
> > ├── sprint/sprint-2
> > └── sprint/sprint-3
> > ```
> >
> > ---
> >
> > ## 👤 Equipo
> >
> > | Rol | Nombre |
> > |-----|--------|
> > | Product Owner | Centro Médico Salud al Día |
> > | Scrum Master | Ignacio Miño Astorga |
> > | Dev Lead | Ignacio Miño Astorga |
> >
> > ---
> >
> > ## 📚 Documentación
> >
> > - [ERS – Especificación de Requisitos de Software](docs/ERS_PlataformaSalud_v1.0.md)
> > - - [Product Backlog](docs/product_backlog.md)
> >   - - [Carta Gantt](docs/carta_gantt.md)
> >     - - [Arquitectura del Sistema](docs/arquitectura.md)
> >      
> >       - ---
> >
> > *Proyecto académico — GRY2201 Gestión de Requisitos — Duoc UC — 2026*
