class SensorNivel:
    def __init__(
        self,
        tag: str,
        valor: float,
        unidade: str = ""
    ):
        self.tag = tag
        self.valor = valor
        self.unidade = unidade

    def resumo(self) -> str:
        texto = f"{self.tag}: {self.valor}"

        if self.unidade:
            texto += f" {self.unidade}"

        return texto