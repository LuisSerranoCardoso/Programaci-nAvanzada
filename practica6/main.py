from ambulatorio import Ambulatorio
from medico import Medico
from adulto import Adulto
from infantil import Infantil
from utils import leer_cadena, leer_int, crear_menu


def main() -> None:
    """Ejecuta las cinco operaciones del menú solicitado."""
    centro = Ambulatorio(leer_cadena('Nombre del ambulatorio: '))
    opciones = ['Dar de alta un médico', 'Dar de alta un paciente y asignarle médico', 'Solicitar una cita', 'Atender la siguiente cita', 'Consultar las citas pendientes y el estado de la consulta', 'Salir']
    while True:
        print(f'\n--- {centro.nombre} ---')
        opcion = crear_menu(opciones)
        if opcion == 6:
            break
        try:
            if opcion == 1:
                identif = leer_cadena('Identificador del médico: ')
                nombre = leer_cadena('Nombre del médico: ')
                horario = leer_cadena('Horario (hh:mm-hh:mm): ')
                medico = Medico(identif, nombre, horario)
                centro.anadir_medico(medico)
                print('Médico dado de alta.')
                continue
            if centro.num_medicos() == 0:
                print('Primero debe dar de alta un médico.')
                continue
            for i in range(centro.num_medicos()):
                medico = centro.obtener_medico(i)
                print(f'{i}. {medico.identif} - {medico.nombre} ({medico.horario})')
            indice = leer_int('Índice del médico (desde 0): ')
            medico = centro.obtener_medico(indice)
            if opcion == 2:
                identif = leer_cadena('Identificador del paciente: ')
                registrado = any((centro.obtener_medico(i).obtener_paciente(identif) is not None for i in range(centro.num_medicos())))
                if registrado:
                    print('El paciente ya tiene un médico asignado en este centro.')
                    continue
                tipo = crear_menu(['Adulto', 'Infantil'])
                if tipo == 1:
                    activo = crear_menu(['En activo', 'No está en activo'])
                    paciente = Adulto(identif, activo == 1)
                else:
                    edad = leer_int('Edad: ')
                    sexo = leer_cadena('Sexo: ')
                    paciente = Infantil(identif, edad, sexo)
                medico.anadir_paciente(paciente)
                print('Paciente dado de alta y asignado al médico.')
            elif opcion == 3:
                identif = leer_cadena('Identificador del paciente: ')
                if medico.obtener_paciente(identif) is None:
                    print('El paciente no está asignado a este médico.')
                    continue
                disponibles = medico.periodos_disponibles()
                if not disponibles:
                    print('No quedan franjas con plazas disponibles.')
                    continue
                print('Franjas disponibles:', ', '.join(disponibles))
                hora = leer_cadena('Hora elegida (hh:mm): ')
                if medico.anadir_cita_paciente(hora, identif):
                    print('Cita asignada.')
                else:
                    print('No se pudo asignar: hora inválida, periodo completo o cita repetida.')
            elif opcion == 4:
                print(medico.siguiente_cita())
            elif opcion == 5:
                print(f'Médico: {medico.nombre}')
                print(f'Horario: {medico.horario}')
                print(f'Pacientes asignados: {medico.num_pacientes()}')
                print(f'Periodos de consulta: {medico.num_periodos()}')
                print(f'Citas pendientes: {medico.total_pacientes_citados()}')
                disponibles = medico.periodos_disponibles()
                print('Franjas con plazas:', ', '.join(disponibles) or 'Ninguna')
                total = sum((centro.obtener_medico(i).total_pacientes_citados() for i in range(centro.num_medicos())))
                print(f'Total de citas pendientes en el centro: {total}')
        except (ValueError, TypeError, IndexError) as error:
            print(f'Error: {error}')


if __name__ == "__main__":
    main()
