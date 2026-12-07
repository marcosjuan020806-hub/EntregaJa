
class MatrizAtendimentos:
    """
    Organiza os agendamentos por dia da semana
    e faixa de horário.
    """

    DIAS = (
        "Segunda",
        "Terca",
        "Quarta",
        "Quinta",
        "Sexta"
    )

    FAIXAS_HORARIO = (
        "08:00-10:00",
        "10:00-12:00",
        "13:00-15:00",
        "15:00-17:00"
    )

    CAPACIDADE_CONSULTORIOS = 8

    def __init__(self):
        self.matriz = [
            [
                []
                for faixa in self.FAIXAS_HORARIO
            ]
            for dia in self.DIAS
        ]

    def obter_indices(self, dia, faixa_horario):
        if dia not in self.DIAS:
            raise ValueError("Dia da semana inválido.")

        if faixa_horario not in self.FAIXAS_HORARIO:
            raise ValueError("Faixa de horário inválida.")

        indice_dia = self.DIAS.index(dia)
        indice_faixa = self.FAIXAS_HORARIO.index(faixa_horario)

        return indice_dia, indice_faixa

    def agendar(self, dia, faixa_horario, paciente, consultorio):
        indice_dia, indice_faixa = self.obter_indices(
            dia, faixa_horario
        )

        if paciente is None:
            raise ValueError("É necessário informar um paciente.")

        if not isinstance(consultorio, int):
            raise TypeError("O consultório deve ser informado como inteiro.")

        if not 1 <= consultorio <= self.CAPACIDADE_CONSULTORIOS:
            raise ValueError("Número de consultório inválido.")

        agendamentos = self.matriz[indice_dia][indice_faixa]

        for agendamento in agendamentos:
            if agendamento["consultorio"] == consultorio:
                raise ValueError(
                    "Esse consultório já possui agendamento nesse horário."
                )

            if agendamento["paciente"].prontuario == paciente.prontuario:
                raise ValueError(
                    "Esse paciente já possui agendamento nesse horário."
                )

        novo_agendamento = {
            "paciente": paciente,
            "consultorio": consultorio,
            "dia": dia,
            "faixa_horario": faixa_horario
        }

        agendamentos.append(novo_agendamento)

        return True

    def consultar_horario(self, dia, faixa_horario):
        indice_dia, indice_faixa = self.obter_indices(
            dia, faixa_horario
        )

        return [
            agendamento.copy()
            for agendamento in self.matriz[indice_dia][indice_faixa]
        ]

    def listar_dia(self, dia):
        if dia not in self.DIAS:
            raise ValueError("Dia da semana inválido.")

        indice_dia = self.DIAS.index(dia)
        resultado = []

        for agendamentos in self.matriz[indice_dia]:
            for agendamento in agendamentos:
                resultado.append(agendamento.copy())

        return resultado

    def cancelar(self, dia, faixa_horario, prontuario):
        indice_dia, indice_faixa = self.obter_indices(
            dia, faixa_horario
        )

        agendamentos = self.matriz[indice_dia][indice_faixa]

        for indice, agendamento in enumerate(agendamentos):
            if agendamento["paciente"].prontuario == prontuario:
                agendamentos.pop(indice)
                return True

        return False

    def quantidade_agendamentos(self):
        quantidade = 0

        for linha in self.matriz:
            for agendamentos in linha:
                quantidade += len(agendamentos)

        return quantidade
